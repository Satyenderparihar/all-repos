#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""video_link_notes_pdf.py — 4K Video Link to Clean Frame-by-Frame PDF Notes Engine.

Extracts from any video link (YouTube, Shorts, Reels, TikTok, Drive/MP4):
  - Metadata (Title, Channel, Duration, Views, Likes, Thumbnail)
  - Everything Added & Used inside the video (Tools, Files/Extensions, Settings, Steps)
  - Chapters Table
  - All Links, HTTP-Resolved Redirects & Social Links (clickable)
  - Real Prompts (on-screen / linked docs / explicit prompt cues)
  - Description, Tags & Hashtags
  - Pinned & Top Comments
  - Full-Width 4K UHD (3840px) Frame-by-Frame Visual Cards with synced spoken notes
  - Clean Timestamped Video Script (single readable section)

Usage:
  python studio.py notes "https://youtu.be/..."
  python studio.py notes "https://youtu.be/..." --every 15
  python studio.py notes "https://youtu.be/..." --save-assets
"""

import argparse
import concurrent.futures
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from datetime import datetime
from pathlib import Path

try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

import requests
from PIL import Image
import fpdf


DEFAULT_NOTES_ROOT = (
    "/sdcard/Download/Satyanarayan_Video_Notes"
    if os.path.isdir("/sdcard/Download")
    else os.path.expanduser("~/Satyanarayan_Video_Notes")
)

EMOJI_REPLACEMENTS = {
    "✅": "[OK]", "☑️": "[OK]", "✔": "[OK]", "❌": "[X]",
    "📥": "[DL]", "📤": "[UP]", "▶": "[>]", "▶️": "[>]",
    "👇": "[v]", "👉": "[->]", "🔗": "[LINK]", "🎬": "[VID]",
    "🎥": "[VID]", "📝": "[NOTE]", "📌": "[PIN]", "🔥": "[*]",
    "⚡": "[!]", "🚀": "[>>]", "💡": "[TIP]", "💬": "[MSG]",
    "🏷️": "[TAG]", "🏷": "[TAG]", "🌐": "[WEB]", "📁": "[DIR]",
    "📄": "[DOC]", "❤️": "<3", "❤": "<3", "👍": "[+1]",
    "•": "-", "–": "-", "—": "--", "“": '"', "”": '"',
    "‘": "'", "’": "'", "…": "...", "\u200b": "", "\ufeff": "",
}

SOCIAL_DOMAINS = {
    "instagram.com": "Instagram", "instagr.am": "Instagram",
    "twitter.com": "X / Twitter", "x.com": "X / Twitter",
    "t.me": "Telegram", "telegram.me": "Telegram",
    "discord.gg": "Discord", "discord.com": "Discord",
    "linkedin.com": "LinkedIn", "facebook.com": "Facebook", "fb.com": "Facebook",
    "threads.net": "Threads", "tiktok.com": "TikTok",
    "linktr.ee": "Linktree", "beacons.ai": "Beacons", "bio.link": "Bio.link",
    "snapchat.com": "Snapchat", "whatsapp.com": "WhatsApp", "wa.me": "WhatsApp",
    "reddit.com": "Reddit", "twitch.tv": "Twitch",
}

CLOUD_CODE_DOMAINS = {
    "drive.google.com": "Google Drive", "docs.google.com": "Google Docs",
    "sheets.google.com": "Google Sheets", "github.com": "GitHub",
    "gist.github.com": "GitHub Gist", "gitlab.com": "GitLab",
    "huggingface.co": "HuggingFace", "colab.research.google.com": "Google Colab",
    "notion.so": "Notion", "notion.site": "Notion", "figma.com": "Figma",
    "gumroad.com": "Gumroad", "dropbox.com": "Dropbox",
}

VIDEO_DOMAINS = {
    "youtube.com": "YouTube", "youtu.be": "YouTube Shortlink",
    "m.youtube.com": "YouTube", "vimeo.com": "Vimeo", "loom.com": "Loom",
}

KNOWN_TOOLS = [
    "Google Flow", "Veo 3.1", "Veo 3", "Veo 2", "Imagen 3", "Nano Banana",
    "Claude in Chrome", "Claude Code", "Claude", "Antigravity", "ChatGPT",
    "Gemini", "DeepSeek", "Remotion", "FFmpeg", "Python", "yt-dlp", "Cartesia",
    "Chrome", "Midjourney", "Runway", "Kling", "Sora", "ElevenLabs", "CapCut",
    "ComfyUI", "Notion", "GitHub", "Google Drive", "Google Docs", "MCP", "Termux",
]


def log(msg: str):
    print(f"[video-notes] {msg}", flush=True)


def sanitize_slug(text: str, max_len: int = 38) -> str:
    """Create a clean underscore slug trimmed at whole-word boundaries."""
    words = re.findall(r"[A-Za-z0-9]+", text or "video")
    if not words:
        return "video"
    out, cur = [], 0
    for w in words:
        add = len(w) + (1 if out else 0)
        if out and cur + add > max_len:
            break
        out.append(w)
        cur += add
    return "_".join(out)[:max_len].strip("_") or "video"


def fmt_mmss(seconds: float) -> str:
    sec = max(0, int(round(seconds)))
    hh, rem = divmod(sec, 3600)
    mm, ss = divmod(rem, 60)
    return f"{hh:02d}:{mm:02d}:{ss:02d}" if hh else f"{mm:02d}:{ss:02d}"


def trim_clean(text: str, max_chars: int = 260) -> str:
    """Trim cleanly on sentence boundary if possible, else word boundary."""
    s = re.sub(r"\s+", " ", (text or "").strip())
    if len(s) <= max_chars:
        return s
    window = s[:max_chars]
    last_dot = max(window.rfind(". "), window.rfind("? "), window.rfind("! "))
    if last_dot >= int(max_chars * 0.55):
        return window[:last_dot + 1].strip()
    cut = window[:max_chars - 3]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut.rstrip(".,;:-") + "..."


def safe_pdf_text(text: str) -> str:
    """Normalize emojis/punctuation and strip unsupported astral glyphs."""
    if not text:
        return ""
    s = str(text)
    for k, v in EMOJI_REPLACEMENTS.items():
        s = s.replace(k, v)
    s = "".join(
        ch for ch in s
        if ord(ch) not in (0xFE0E, 0xFE0F, 0x200D) and ord(ch) <= 0xFFFF
    )
    return re.sub(
        r"\S{94,}",
        lambda m: " ".join(m.group(0)[i:i + 90] for i in range(0, len(m.group(0)), 90)),
        s,
    )


def resolve_font_paths() -> dict:
    here = Path(__file__).resolve()
    studio_root = next((p for p in here.parents if (p / "studio.py").exists()), here.parents[2])
    fonts_dir = studio_root / "📁 🔤 Display Fonts"

    def _pick(cands):
        return next((p for p in cands if os.path.isfile(p)), None)

    return {
        "reg": _pick([
            "/system/fonts/DroidSans.ttf",
            "/system/fonts/Roboto-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]),
        "bold": _pick([
            "/system/fonts/DroidSans-Bold.ttf",
            str(fonts_dir / "english" / "LiberationSans-Bold.ttf"),
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]),
        "hi_reg": _pick([
            "/system/fonts/NotoSansDevanagari-VF.ttf",
            str(fonts_dir / "hindi" / "NotoSansDevanagari-VF.ttf"),
        ]),
        "hi_bold": _pick([
            str(fonts_dir / "hindi" / "Baloo2-Bold.ttf"),
            "/system/fonts/NotoSansDevanagari-VF.ttf",
        ]),
    }


def probe_video_info(video_path: str) -> tuple:
    """Return (duration_sec, width_px, height_px) via ffprobe."""
    try:
        out = subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height:format=duration",
             "-of", "json", video_path],
            text=True,
        )
        data = json.loads(out)
        dur = float((data.get("format") or {}).get("duration") or 0.0)
        st = (data.get("streams") or [{}])[0]
        return dur, int(st.get("width") or 0), int(st.get("height") or 0)
    except Exception:
        return 0.0, 0, 0


def fetch_video_metadata(url: str, max_comments: int, info_json_path: Path, cookies_file: str = None) -> dict:
    if os.path.isfile(url):
        p = Path(url).resolve()
        dur, w, h = probe_video_info(str(p))
        meta = {
            "id": sanitize_slug(p.stem, 20), "title": p.stem,
            "webpage_url": str(p), "uploader": "Local File", "channel_url": "",
            "duration": dur, "width": w, "height": h,
            "description": f"Local file: {p}", "tags": [], "chapters": [], "comments": [],
            "_is_local": True, "_local_path": str(p),
        }
        info_json_path.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
        return meta

    base_cmd = ["yt-dlp", "--dump-single-json", "--no-download", "--no-warnings"]
    if cookies_file and os.path.isfile(cookies_file):
        base_cmd += ["--cookies", cookies_file]
    cmd = (
        base_cmd + ["--write-comments", "--extractor-args", f"youtube:max_comments={max_comments},all,12", url]
        if max_comments > 0 else base_cmd + [url]
    )
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0 or not proc.stdout.strip():
        err_low = (proc.stderr or "").lower()
        if "sign in to confirm" in err_low or "not a bot" in err_low or "cookies" in err_low:
            raise RuntimeError(
                "YouTube anti-bot / sign-in gate active. Pass a valid Netscape cookies.txt via "
                "--cookies <path> (or YOUTUBE_COOKIES env var), or pass a local .mp4 file path."
            )
        proc = subprocess.run(base_cmd + [url], capture_output=True, text=True)
    if proc.returncode != 0 or not proc.stdout.strip():
        raise RuntimeError(f"yt-dlp metadata fetch failed: {proc.stderr.strip()[:400]}")

    meta = json.loads(proc.stdout)
    if meta.get("_type") == "playlist" and meta.get("entries"):
        meta = meta["entries"][0]
    info_json_path.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    return meta


def _clean_vtt_or_srt(raw: str) -> list:
    def _ts(ts: str) -> float:
        parts = ts.replace(",", ".").strip().split(":")
        if len(parts) == 3:
            return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
        if len(parts) == 2:
            return int(parts[0]) * 60 + float(parts[1])
        return 0.0

    segs, last_txt = [], ""
    for blk in re.split(r"\r?\n\r?\n+", raw.strip()):
        lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
        ts_line = next((ln for ln in lines if "-->" in ln), None)
        if not ts_line:
            continue
        m = re.search(r"(\d+:[\d:.]+)\s*-->\s*(\d+:[\d:.]+)", ts_line)
        if not m:
            continue
        body = [re.sub(r"<[^>]+>", "", ln).strip() for ln in lines[lines.index(ts_line) + 1:]]
        txt = re.sub(r"\s+", " ", html.unescape(" ".join(x for x in body if x))).strip()
        if txt and txt != last_txt:
            t0, t1 = _ts(m.group(1)), _ts(m.group(2))
            segs.append({"start": t0, "end": t1, "mmss": fmt_mmss(t0), "text": txt})
            last_txt = txt
    return segs


def merge_transcript_paragraphs(segments: list, max_window_sec: float = 20.0, min_chars: int = 150) -> list:
    if not segments:
        return []
    blocks, buf = [], []
    cur_start, cur_end = segments[0]["start"], segments[0]["end"]

    for seg in segments:
        txt = seg["text"].strip()
        if not txt:
            continue
        buf.append(txt)
        cur_end = max(cur_end, seg["end"])
        joined = " ".join(buf)
        elapsed = seg["start"] - cur_start
        if (txt.endswith((".", "?", "!")) and (len(joined) >= min_chars or elapsed >= 12.0)) or elapsed >= max_window_sec:
            blocks.append({"start": cur_start, "end": cur_end, "mmss": fmt_mmss(cur_start),
                           "text": re.sub(r"\s+", " ", joined).strip()})
            buf = []
            cur_start = seg["end"]
    if buf:
        blocks.append({"start": cur_start, "end": cur_end, "mmss": fmt_mmss(cur_start),
                       "text": re.sub(r"\s+", " ", " ".join(buf)).strip()})
    return blocks


def fetch_transcript(meta: dict, preferred_langs: list) -> dict:
    chosen_lang, chosen_tracks = None, None
    for src_map in (meta.get("subtitles") or {}, meta.get("automatic_captions") or {}):
        if not src_map:
            continue
        for lang in preferred_langs:
            if src_map.get(lang):
                chosen_lang, chosen_tracks = lang, src_map[lang]
                break
        if chosen_tracks:
            break
        first_key = next(iter(src_map.keys()), None)
        if first_key:
            chosen_lang, chosen_tracks = first_key, src_map[first_key]
            break

    if not chosen_tracks:
        return {"lang": None, "segments": [], "paragraphs": [], "full_text": ""}

    track = next(
        (t for ext in ("json3", "vtt", "srt") for t in chosen_tracks if t.get("ext") == ext and t.get("url")),
        None,
    )
    segments = []
    if track:
        try:
            resp = requests.get(track["url"], timeout=12, headers={"User-Agent": "Mozilla/5.0"})
            resp.raise_for_status()
            if track["ext"] == "json3":
                for ev in resp.json().get("events", []):
                    t0 = ev.get("tStartMs", 0) / 1000.0
                    dur = ev.get("dDurationMs", 2500) / 1000.0
                    txt = re.sub(r"\s+", " ", html.unescape("".join(s.get("utf8", "") for s in ev.get("segs", [])).replace("\n", " "))).strip()
                    if txt:
                        segments.append({"start": round(t0, 2), "end": round(t0 + dur, 2), "mmss": fmt_mmss(t0), "text": txt})
            else:
                segments = _clean_vtt_or_srt(resp.text)
        except Exception as exc:
            log(f"Transcript fetch warning ({chosen_lang}): {exc}")

    paragraphs = merge_transcript_paragraphs(segments)
    full_text = re.sub(r"\s+", " ", " ".join(s["text"] for s in segments)).strip()
    return {"lang": chosen_lang, "segments": segments, "paragraphs": paragraphs, "full_text": full_text}


def _classify_url(url: str) -> tuple:
    host = urllib.parse.urlparse(url).netloc.lower().lstrip("www.")
    for dom_map, cat in ((SOCIAL_DOMAINS, "Social"), (CLOUD_CODE_DOMAINS, "Cloud / Docs"), (VIDEO_DOMAINS, "Video")):
        for dom, label in dom_map.items():
            if host == dom or host.endswith("." + dom):
                return (cat, label)
    return ("Website / Link", host or "External")


def _resolve_single_redirect(item: dict) -> dict:
    url, final_url = item["original_url"], item["original_url"]
    try:
        r = requests.head(url, allow_redirects=True, timeout=5, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code in (403, 405, 501) or not r.url:
            r = requests.get(url, allow_redirects=True, timeout=6, stream=True, headers={"User-Agent": "Mozilla/5.0"})
            r.close()
        if r.url:
            final_url = r.url
    except Exception:
        pass
    cat, platform = _classify_url(final_url)
    return {**item, "final_url": final_url, "was_redirected": final_url.rstrip("/") != url.rstrip("/"), "category": cat, "platform": platform}


def _peek_google_link(url: str) -> dict:
    try:
        if "docs.google.com/document/d/" in url:
            m = re.search(r"document/d/([a-zA-Z0-9_\-]+)", url)
            if m:
                r = requests.get(f"https://docs.google.com/document/d/{m.group(1)}/export?format=txt", timeout=6)
                if r.status_code == 200 and r.text.strip():
                    return {"url": url, "type": "Google Doc", "content": r.text.strip()[:3000]}
        elif "drive.google.com/drive/folders/" in url:
            r = requests.get(url, timeout=6, headers={"User-Agent": "Mozilla/5.0"})
            if r.status_code == 200:
                tm = re.search(r"<title>(.*?)</title>", r.text, re.I | re.S)
                title = html.unescape(tm.group(1)).strip() if tm else "Google Drive Folder"
                items = sorted(set(
                    html.unescape(x) for x in re.findall(r'aria-label="([^"]{3,100})"', r.text)
                    if any(w in x.lower() for w in (".md", ".txt", ".json", ".zip", ".pdf", "readme", "prompt", "extension"))
                ))[:12]
                return {"url": url, "type": "Google Drive Folder", "title": title, "items": items}
    except Exception:
        pass
    return {}


def extract_and_resolve_links(meta: dict) -> dict:
    url_re = re.compile(r"https?://[^\s<>()\"'\]]+")
    seen = {}

    def _add(raw_u: str, source: str):
        u = raw_u.rstrip(".,;:!?)")
        if u not in seen:
            seen[u] = {"original_url": u, "sources": [source]}
        elif source not in seen[u]["sources"]:
            seen[u]["sources"].append(source)

    if meta.get("webpage_url"):
        _add(meta["webpage_url"], "Video")
    if meta.get("channel_url"):
        _add(meta["channel_url"], "Channel")
    if meta.get("uploader_url") and meta.get("uploader_url") != meta.get("channel_url"):
        _add(meta["uploader_url"], "Channel Handle")

    desc = meta.get("description") or ""
    for u in url_re.findall(desc):
        _add(u, "Description")
    for c in (meta.get("comments") or []):
        tag = "Pinned Comment" if c.get("is_pinned") else f"Comment ({c.get('author') or 'User'})"
        for u in url_re.findall(c.get("text") or ""):
            _add(u, tag)

    records = [{"original_url": k, "source": ", ".join(v["sources"])} for k, v in seen.items()]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        resolved = list(ex.map(_resolve_single_redirect, records))

    drive_targets = [
        r["final_url"] for r in resolved
        if "drive.google.com/drive/folders/" in r["final_url"] or "docs.google.com/document/d/" in r["final_url"]
    ][:4]
    drive_insights = []
    if drive_targets:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            drive_insights = [x for x in ex.map(_peek_google_link, drive_targets) if x]

    return {
        "links": resolved,
        "hashtags": sorted(set(re.findall(r"#[A-Za-z0-9_]{2,50}", desc))),
        "drive_insights": drive_insights,
    }


def download_thumbnail_and_hq_video(
    meta: dict,
    info_json_path: Path,
    temp_dir: Path,
    skip_video: bool,
    hq: bool = True,
    cookies_file: str = None,
) -> tuple:
    """Download high-res thumbnail + up to 4K/1080p crisp video stream."""
    thumb_path = temp_dir / "thumb.jpg"
    vid_path = temp_dir / "video.mp4"
    if meta.get("_is_local"):
        p = Path(meta["_local_path"])
        return (None, p if p.is_file() else None)

    def _get_thumb():
        t_url = meta.get("thumbnail") or (meta.get("thumbnails") or [{}])[-1].get("url")
        if not t_url:
            return None
        try:
            r = requests.get(t_url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            r.raise_for_status()
            raw_t = temp_dir / "thumb_raw"
            raw_t.write_bytes(r.content)
            with Image.open(raw_t) as im:
                im = im.convert("RGB")
                im.save(thumb_path, "JPEG", quality=94)
            return thumb_path
        except Exception:
            return None

    def _get_video():
        if skip_video:
            return None
        fmt = (
            "bestvideo[height<=2160][vcodec^=avc1]/bestvideo[height<=2160][ext=mp4]/bestvideo[height<=2160]/best[height<=2160]/best"
            if hq else
            "bestvideo[height<=1080][vcodec^=avc1]/bestvideo[height<=1080][ext=mp4]/best[height<=1080]/best"
        )
        cmd = [
            "yt-dlp", "--load-info-json", str(info_json_path),
            "-f", fmt, "--concurrent-fragments", "4", "--no-part", "--no-warnings",
            "-o", str(vid_path),
        ]
        if cookies_file and os.path.isfile(cookies_file):
            cmd[1:1] = ["--cookies", cookies_file]
        subprocess.run(cmd, capture_output=True, text=True)
        if vid_path.is_file() and vid_path.stat().st_size > 1000:
            return vid_path
        return next((c for c in temp_dir.glob("video.*") if c.is_file() and c.stat().st_size > 1000), None)

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
        return (ex.submit(_get_thumb).result(), ex.submit(_get_video).result())


def _parse_chapters(meta: dict, duration: float) -> list:
    chaps = meta.get("chapters") or []
    if chaps:
        return [
            {"start": float(c.get("start_time", 0)), "end": float(c.get("end_time", duration)),
             "mmss": fmt_mmss(float(c.get("start_time", 0))), "title": (c.get("title") or "Section").strip()}
            for c in chaps
        ]
    parsed = []
    for line in (meta.get("description") or "").splitlines():
        m = re.match(r"^\s*(\d{1,2}:\d{2}(?::\d{2})?)\s*[-–|:]?\s*(.+)$", line.strip())
        if m:
            parts = [int(x) for x in m.group(1).split(":")]
            sec = parts[0] * 3600 + parts[1] * 60 + parts[2] if len(parts) == 3 else parts[0] * 60 + parts[1]
            parsed.append({"start": float(sec), "mmss": fmt_mmss(sec), "title": m.group(2).strip()})
    for i, c in enumerate(parsed):
        c["end"] = parsed[i + 1]["start"] if i + 1 < len(parsed) else duration
    return parsed


def _chapter_for_time(t: float, chapters: list) -> str:
    for c in chapters:
        if c["start"] <= t < max(c["end"], c["start"] + 1):
            return c["title"]
    return chapters[-1]["title"] if chapters else ""


def _script_for_frame(t: float, paragraphs: list, segments: list) -> str:
    for p in paragraphs:
        if p["start"] <= t <= p["end"] + 2.0:
            return trim_clean(p["text"], 265)
    if segments:
        nearest = min(segments, key=lambda s: abs(s["start"] - t))
        return trim_clean(nearest["text"], 220)
    return "Visual frame."


def extract_frames_4k(
    video_path: Path,
    duration: float,
    chapters: list,
    transcript: dict,
    frames_dir: Path,
    every: float = 0.0,
    max_frames: int = 24,
    uhd_4k: bool = True,
) -> list:
    """Extract ultra-sharp 4K UHD (3840px wide) or native resolution storyboard frames."""
    if not video_path or not video_path.is_file():
        return []
    frames_dir.mkdir(parents=True, exist_ok=True)
    probed_dur, vw, vh = probe_video_info(str(video_path))
    dur = duration or probed_dur or 60.0
    step = float(every) if (every and every > 0) else max(2.0, round(dur / max(10, max_frames), 1))

    ticks = []
    t = 2.0 if dur > 6 else 0.5
    while t < max(0.5, dur - 0.5):
        ticks.append(round(t, 2))
        t += step
    for c in chapters:
        ct = round(min(max(0.5, dur - 1.0), c["start"] + 2.0), 2)
        if not any(abs(ct - x) < max(2.0, step * 0.4) for x in ticks):
            ticks.append(ct)
    ticks = sorted(set(ticks))
    if not every and max_frames > 0 and len(ticks) > max_frames:
        stride = len(ticks) / float(max_frames)
        ticks = [ticks[int(i * stride)] for i in range(max_frames)]

    # Build 4K crisp filter: native if already >= 3840 wide (landscape) or >= 2160 wide (portrait), else crisp Lanczos + unsharp
    if uhd_4k:
        is_portrait = vh > vw if (vw and vh) else False
        target_w = 2160 if is_portrait else 3840
        if vw and vw >= target_w:
            vf = "unsharp=3:3:0.35:3:3:0.0"
        else:
            vf = f"scale={target_w}:-2:flags=lanczos,unsharp=5:5:0.65:5:5:0.0"
    else:
        vf = "unsharp=3:3:0.4:3:3:0.0"

    paragraphs = transcript.get("paragraphs") or []
    segments = transcript.get("segments") or []

    def _grab(idx_ts):
        idx, ts = idx_ts
        out_jpg = frames_dir / f"frame_{idx:03d}_{fmt_mmss(ts).replace(':', '-')}.jpg"
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ts), "-i", str(video_path),
             "-frames:v", "1", "-vf", vf, "-q:v", "2", str(out_jpg)],
            check=False,
        )
        if out_jpg.is_file() and out_jpg.stat().st_size > 500:
            return {
                "index": idx, "timestamp": ts, "mmss": fmt_mmss(ts),
                "path": str(out_jpg), "filename": out_jpg.name,
                "chapter": _chapter_for_time(ts, chapters),
                "spoken_text": _script_for_frame(ts, paragraphs, segments),
            }
        return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        return [r for r in ex.map(_grab, enumerate(ticks, 1)) if r]


def extract_whats_added(meta: dict, transcript: dict, links_info: dict, details_extra: dict) -> list:
    """Build structured breakdown of everything added, used, and configured inside the video."""
    items = []
    if details_extra:
        for block in details_extra.get("sections", []):
            if block.get("title") and block.get("body"):
                items.append({"title": block["title"], "body": block["body"]})
        if items:
            return items

    full_text = transcript.get("full_text") or ""
    desc = meta.get("description") or ""
    combined = f"{meta.get('title', '')}\n{desc}\n{full_text}"

    tools = [t for t in KNOWN_TOOLS if re.search(rf"\b{re.escape(t)}\b", combined, re.I)]
    if tools:
        items.append({"title": "Tools, AI Models & Platforms Used", "body": ", ".join(tools)})

    files_found = sorted(set(re.findall(r"\b[A-Za-z0-9_\-]+\.(?:zip|xlsx|csv|json|py|md|pdf|txt)\b", combined, re.I)))
    drive_files = [it for d in links_info.get("drive_insights", []) for it in d.get("items", [])]
    all_files = sorted(set(files_found + drive_files))
    if all_files:
        items.append({"title": "Files, Extensions & Demo Assets Referenced", "body": ", ".join(all_files)})

    settings = []
    for pat, label in [
        (r"\b9\s*[x:]\s*16\b", "Aspect Ratio: 9:16 Vertical"),
        (r"\b16\s*[x:]\s*9\b", "Aspect Ratio: 16:9 Widescreen"),
        (r"\b(\d+)\s+credits?\b", None),
        (r"\bdeveloper mode\b", "Chrome Extensions: Developer mode ON + Load unpacked"),
        (r"\bslash\s+([A-Za-z0-9_\s]{2,25})", None),
    ]:
        for m in re.finditer(pat, combined, re.I):
            val = label or m.group(0).strip()
            if val not in settings:
                settings.append(val)
    if settings:
        items.append({"title": "Settings, Shortcuts & Parameters Shown", "body": " | ".join(settings[:10])})

    return items


def collect_real_prompts(transcript: dict, links_info: dict, extra_prompts: list) -> list:
    prompts = []
    for ep in extra_prompts or []:
        if isinstance(ep, dict) and ep.get("prompt"):
            prompts.append({"label": ep.get("label") or "Extracted Prompt", "text": ep["prompt"]})
        elif isinstance(ep, str) and ep.strip():
            prompts.append({"label": "Prompt", "text": ep.strip()})

    for di in links_info.get("drive_insights", []):
        if di.get("content"):
            prompts.append({"label": f"Linked Google Doc ({di['url']})", "text": trim_clean(di["content"], 800)})

    cue_re = re.compile(r"\b(in the prompt|tell claude|ask claude|create another scene|type slash|shortcut)\b", re.I)
    for p in transcript.get("paragraphs") or []:
        if cue_re.search(p["text"]):
            prompts.append({"label": f"Spoken Instruction [{p['mmss']}]", "text": p["text"]})

    return prompts[:12]


class CleanNotesPDF(fpdf.FPDF):
    """High-resolution editorial A4 PDF layout with full-width 4K frame cards."""

    def __init__(self, title: str, url: str, fonts: dict):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_margins(14, 14, 14)
        self.set_auto_page_break(auto=True, margin=15)
        self.doc_title = safe_pdf_text(title)[:68]
        self.doc_url = url or ""
        self._fonts = fonts
        if fonts.get("reg"):
            self.add_font("Body", "", fonts["reg"])
            self.add_font("Body", "B", fonts.get("bold") or fonts["reg"])
            self.ff = "Body"
        else:
            self.ff = "Helvetica"
        if fonts.get("hi_reg"):
            self.add_font("Hindi", "", fonts["hi_reg"])
            self.add_font("Hindi", "B", fonts.get("hi_bold") or fonts["hi_reg"])
            self.set_fallback_fonts(["Hindi"])

    def font(self, style: str = "", size: float = 9.5):
        self.set_font(self.ff, style, size)

    def header(self):
        if self.page_no() == 1:
            return
        self.set_xy(14, 7)
        self.font("B", 8)
        self.set_text_color(100, 116, 139)
        self.cell(self.epw * 0.65, 5, self.doc_title, link=self.doc_url)
        self.font("", 8)
        self.cell(self.epw * 0.35, 5, "Satyanarayan 4K Video Notes", align="R")
        self.set_draw_color(226, 232, 240)
        self.line(14, 12.5, 196, 12.5)
        self.set_xy(14, 15)

    def footer(self):
        self.set_y(-11)
        self.set_draw_color(226, 232, 240)
        self.line(14, self.get_y(), 196, self.get_y())
        self.set_xy(14, -9.5)
        self.font("", 8)
        self.set_text_color(100, 116, 139)
        self.cell(self.epw * 0.7, 5, safe_pdf_text(self.doc_url), link=self.doc_url)
        self.cell(self.epw * 0.3, 5, f"Page {self.page_no()} / {{nb}}", align="R")

    def section(self, title: str):
        if self.get_y() > 246:
            self.add_page()
        self.ln(4)
        y = self.get_y()
        self.set_fill_color(37, 99, 235)
        self.rect(14, y + 0.8, 2.4, 5.4, "F")
        self.set_xy(18.8, y)
        self.font("B", 11.5)
        self.set_text_color(26, 34, 51)
        self.cell(self.epw - 4.8, 7, safe_pdf_text(title), new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(226, 232, 240)
        self.line(14, self.get_y() + 0.5, 196, self.get_y() + 0.5)
        self.ln(3)
        self.set_x(14)

    def measure_lines(self, text: str, w: float, style: str = "", size: float = 9.0) -> list:
        self.font(style, size)
        return self.multi_cell(w, 4.6, safe_pdf_text(text), dry_run=True, output="LINES")

    def padded_card(self, title: str, body: str, link: str = "", accent_rgb=(226, 232, 240), bg_rgb=(248, 250, 252)):
        pad_x, pad_y = 4.2, 3.2
        inner_w = self.epw - pad_x * 2
        t_lines = self.measure_lines(title, inner_w, "B", 9.0) if title else []
        b_lines = self.measure_lines(body, inner_w, "", 8.8) if body else []
        box_h = pad_y * 2 + len(t_lines) * 4.5 + len(b_lines) * 4.4 + (1.0 if (t_lines and b_lines) else 0)
        if self.get_y() + box_h > 278:
            self.add_page()
        y = self.get_y()
        self.set_fill_color(*bg_rgb)
        self.set_draw_color(226, 232, 240)
        self.rect(14, y, self.epw, box_h, "DF")
        self.set_fill_color(*accent_rgb)
        self.rect(14, y, 2.0, box_h, "F")
        cur_y = y + pad_y
        if t_lines:
            self.set_xy(14 + pad_x, cur_y)
            self.set_text_color(26, 34, 51)
            self.font("B", 9.0)
            self.multi_cell(inner_w, 4.5, safe_pdf_text(title), new_x="LMARGIN", new_y="NEXT")
            cur_y = self.get_y() + 0.8
        if b_lines:
            self.set_xy(14 + pad_x, cur_y)
            self.set_text_color(37, 99, 235) if link else self.set_text_color(51, 65, 85)
            self.font("", 8.8)
            self.multi_cell(inner_w, 4.4, safe_pdf_text(body), new_x="LMARGIN", new_y="NEXT", link=link)
        self.set_xy(14, y + box_h + 2.5)


def build_clean_pdf(bundle: dict, out_pdf: Path):
    meta = bundle["meta"]
    whats_added = bundle["whats_added"]
    links_info = bundle["links_info"]
    chapters = bundle["chapters"]
    prompts = bundle["prompts"]
    transcript = bundle["transcript"]
    frames = bundle["frames"]
    thumb_path = bundle.get("thumb_path")

    pdf = CleanNotesPDF(meta.get("title", "Video Notes"), meta.get("webpage_url", ""), resolve_font_paths())
    pdf.alias_nb_pages()
    pdf.add_page()

    # Header + Thumbnail
    pdf.set_fill_color(26, 34, 51)
    pdf.rect(0, 0, 210, 4, "F")
    pdf.set_xy(14, 10)
    pdf.font("B", 8.5)
    pdf.set_text_color(37, 99, 235)
    pdf.cell(pdf.epw, 5, "4K VIDEO NOTES & COMPLETE CONTENT BREAKDOWN", new_x="LMARGIN", new_y="NEXT")

    start_y = pdf.get_y() + 1
    has_thumb = bool(thumb_path and os.path.isfile(thumb_path))
    left_w = 108 if has_thumb else pdf.epw
    if has_thumb:
        try:
            pdf.image(str(thumb_path), x=128, y=start_y, w=68)
        except Exception:
            has_thumb = False
            left_w = pdf.epw

    pdf.set_xy(14, start_y)
    pdf.font("B", 14.5)
    pdf.set_text_color(15, 23, 42)
    pdf.multi_cell(left_w, 6.4, safe_pdf_text(meta.get("title", "Untitled Video")), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_x(14)
    pdf.font("B", 9.2)
    pdf.set_text_color(30, 41, 59)
    pdf.cell(left_w, 5, safe_pdf_text(f"Channel: {meta.get('uploader') or meta.get('channel') or 'Unknown'}"),
             new_x="LMARGIN", new_y="NEXT", link=meta.get("channel_url") or "")
    pdf.set_x(14)
    pdf.font("", 8.8)
    pdf.set_text_color(100, 116, 139)
    pdf.multi_cell(
        left_w, 4.6,
        safe_pdf_text(
            f"Duration: {fmt_mmss(meta.get('duration') or 0)}  |  Views: {meta.get('view_count', 'N/A')}  |  "
            f"Likes: {meta.get('like_count', 'N/A')}  |  4K Frames: {len(frames)}"
        ),
        new_x="LMARGIN", new_y="NEXT",
    )
    pdf.set_x(14)
    pdf.font("B", 8.8)
    pdf.set_text_color(37, 99, 235)
    vid_url = meta.get("webpage_url") or ""
    pdf.multi_cell(left_w, 4.8, safe_pdf_text(f"Watch: {vid_url}"), link=vid_url, new_x="LMARGIN", new_y="NEXT")
    pdf.set_xy(14, max(pdf.get_y() + 4, start_y + 42 if has_thumb else pdf.get_y() + 4))

    # 1. WHAT IS ADDED & USED INSIDE THE VIDEO
    if whats_added:
        pdf.section("1. Everything Added & Used in This Video")
        for item in whats_added:
            pdf.padded_card(item["title"], item["body"], accent_rgb=(16, 185, 129), bg_rgb=(245, 253, 250))

    # 2. CHAPTERS
    if chapters:
        pdf.section("2. Video Chapters")
        for idx, ch in enumerate(chapters):
            y = pdf.get_y()
            if y > 272:
                pdf.add_page()
                y = pdf.get_y()
            if idx % 2 == 0:
                pdf.set_fill_color(248, 250, 252)
                pdf.rect(14, y, pdf.epw, 6.5, "F")
            pdf.set_xy(16, y + 1)
            pdf.font("B", 8.8)
            pdf.set_text_color(37, 99, 235)
            pdf.cell(22, 4.5, ch["mmss"])
            pdf.font("", 9.0)
            pdf.set_text_color(30, 41, 59)
            pdf.cell(pdf.epw - 26, 4.5, safe_pdf_text(ch["title"]), new_x="LMARGIN", new_y="NEXT")
            pdf.set_y(y + 6.5)

    # 3. LINKS, REDIRECTS & SOCIALS
    pdf.section("3. Links, Redirects & Social Links")
    for idx, lk in enumerate(links_info.get("links", []), 1):
        title = f"{idx}. {lk['platform']} ({lk['category']} | {lk['source']})"
        body = f"Short URL: {lk['original_url']}\nFinal Target: {lk['final_url']}" if lk["was_redirected"] else lk["final_url"]
        pdf.padded_card(title, body, link=lk["final_url"], accent_rgb=(37, 99, 235))
    for di in links_info.get("drive_insights", []):
        items_txt = ", ".join(di.get("items", []))
        if items_txt:
            pdf.padded_card(di.get("title", "Google Drive Folder"), f"Files detected: {items_txt}", link=di.get("url", ""), accent_rgb=(16, 185, 129))

    # 4. PROMPTS
    if prompts:
        pdf.section("4. Prompts & Key Instructions")
        for pr in prompts:
            pdf.padded_card(pr["label"], pr["text"], accent_rgb=(99, 102, 241), bg_rgb=(245, 247, 255))

    # 5. DESCRIPTION & TAGS
    pdf.section("5. Description, Tags & Hashtags")
    tags = meta.get("tags") or []
    hashtags = links_info.get("hashtags") or []
    tag_body = (f"Hashtags: {' '.join(hashtags)}\n" if hashtags else "") + f"Tags ({len(tags)}): {', '.join(tags) if tags else 'None'}"
    pdf.padded_card("Tags & Hashtags", tag_body, accent_rgb=(100, 116, 139))
    pdf.padded_card("Video Description", meta.get("description") or "(No description)", accent_rgb=(148, 163, 184))

    # 6. COMMENTS
    comments = meta.get("comments") or []
    if comments:
        pdf.section(f"6. Comments ({len(comments)})")
        sorted_c = sorted(comments, key=lambda c: (not bool(c.get("is_pinned")), -(c.get("like_count") or 0)))
        for c in sorted_c[:30]:
            is_pin = bool(c.get("is_pinned"))
            badge = "[PINNED] " if is_pin else ""
            pdf.padded_card(
                f"{badge}{c.get('author') or 'User'}  ({c.get('like_count') or 0} likes)",
                c.get("text") or "",
                accent_rgb=(217, 119, 6) if is_pin else (203, 213, 225),
                bg_rgb=(255, 251, 235) if is_pin else (248, 250, 252),
            )

    # 7. FULL-WIDTH 4K FRAME-BY-FRAME VISUAL NOTES (2 LARGE CRISP FRAMES PER PAGE)
    if frames:
        pdf.add_page()
        pdf.section(f"7. Frame-by-Frame 4K Visual Notes ({len(frames)} Frames)")
        for fr in frames:
            spoken = trim_clean(fr.get("spoken_text") or "", 260)
            cap_lines = pdf.measure_lines(spoken, pdf.epw - 6, "", 8.6)
            try:
                with Image.open(fr["path"]) as im:
                    iw, ih = im.size
                ratio = ih / max(1, iw)
            except Exception:
                ratio = 9.0 / 16.0

            max_img_w = pdf.epw - 4.0
            max_img_h = 98.0
            draw_w = max_img_w
            draw_h = draw_w * ratio
            if draw_h > max_img_h:
                draw_h = max_img_h
                draw_w = draw_h / max(0.1, ratio)

            header_h = 7.5
            cap_h = max(9.0, len(cap_lines) * 4.3 + 3.5)
            card_h = header_h + draw_h + cap_h + 4.0

            if pdf.get_y() + card_h > 280:
                pdf.add_page()

            y = pdf.get_y()
            pdf.set_fill_color(248, 250, 252)
            pdf.set_draw_color(210, 218, 230)
            pdf.rect(14, y, pdf.epw, card_h, "DF")

            # Card header bar
            pdf.set_fill_color(26, 34, 51)
            pdf.rect(14, y, pdf.epw, header_h, "F")
            pdf.set_xy(17, y + 1.4)
            pdf.font("B", 8.8)
            pdf.set_text_color(245, 195, 66)
            pdf.cell(34, 4.8, f"FRAME #{fr['index']:02d}  |  {fr['mmss']}")
            pdf.set_text_color(241, 245, 249)
            pdf.font("", 8.6)
            pdf.cell(pdf.epw - 40, 4.8, safe_pdf_text(fr.get("chapter") or ""), align="R")

            # Crisp 4K image
            ix = 14 + (pdf.epw - draw_w) / 2.0
            iy = y + header_h + 2.0
            try:
                pdf.image(fr["path"], x=ix, y=iy, w=draw_w, h=draw_h)
            except Exception:
                pass

            # Spoken caption directly below image
            pdf.set_xy(17, iy + draw_h + 2.0)
            pdf.font("", 8.6)
            pdf.set_text_color(30, 41, 59)
            pdf.multi_cell(pdf.epw - 6, 4.3, safe_pdf_text(spoken), new_x="LMARGIN", new_y="NEXT")
            pdf.set_xy(14, y + card_h + 4.0)

    # 8. COMPLETE VIDEO SCRIPT
    paragraphs = transcript.get("paragraphs") or []
    if paragraphs:
        pdf.add_page()
        pdf.section("8. Complete Video Script")
        for p in paragraphs:
            if pdf.get_y() > 268:
                pdf.add_page()
            pdf.set_x(14)
            pdf.font("B", 8.8)
            pdf.set_text_color(37, 99, 235)
            pdf.cell(14, 4.8, f"[{p['mmss']}]")
            pdf.font("", 9.2)
            pdf.set_text_color(30, 41, 59)
            pdf.multi_cell(pdf.epw - 14, 4.8, safe_pdf_text(p["text"]), new_x="LMARGIN", new_y="NEXT")
            pdf.ln(2)

    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(out_pdf))


def run_pipeline(
    url: str,
    out_pdf: str = None,
    every: float = 0.0,
    max_frames: int = 24,
    max_comments: int = 50,
    langs: str = "en,en-orig,hi",
    skip_video: bool = False,
    prompts_json: str = None,
    details_json: str = None,
    save_assets: bool = False,
    uhd_4k: bool = True,
    cookies_file: str = None,
    artifact_dir: str = None,
) -> dict:
    """Run Video-Link -> 4K Full-Width Frame-by-Frame PDF pipeline."""
    t0 = datetime.now()
    preferred_langs = [x.strip() for x in langs.split(",") if x.strip()]
    cookies = cookies_file or os.environ.get("YOUTUBE_COOKIES")
    extra_prompts = json.loads(Path(prompts_json).read_text(encoding="utf-8")) if (prompts_json and os.path.isfile(prompts_json)) else []
    details_extra = json.loads(Path(details_json).read_text(encoding="utf-8")) if (details_json and os.path.isfile(details_json)) else {}

    with tempfile.TemporaryDirectory(prefix="vidnotes_") as tmp:
        temp_dir = Path(tmp)
        info_json_path = temp_dir / "info.json"

        log(f"1/4 Fetching metadata & comments: {url}")
        meta = fetch_video_metadata(url, max_comments=max_comments, info_json_path=info_json_path, cookies_file=cookies)
        vid_id = sanitize_slug(meta.get("id") or "video", 20)
        title_slug = sanitize_slug(meta.get("title") or "notes", 34)
        base_name = f"{title_slug}_{vid_id}"

        root_dir = Path(DEFAULT_NOTES_ROOT)
        root_dir.mkdir(parents=True, exist_ok=True)
        frames_dir = (root_dir / f"{base_name}_4K_Frames") if save_assets else (temp_dir / "frames")

        log("2/4 Fetching transcript, resolving links & downloading highest quality video (up to 4K/1080p)...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
            f_tr = ex.submit(fetch_transcript, meta, preferred_langs)
            f_lk = ex.submit(extract_and_resolve_links, meta)
            f_md = ex.submit(download_thumbnail_and_hq_video, meta, info_json_path, temp_dir, skip_video, uhd_4k, cookies)
            transcript = f_tr.result()
            links_info = f_lk.result()
            thumb_path, video_path = f_md.result()

        duration = float(meta.get("duration") or 0)
        chapters = _parse_chapters(meta, duration)

        log(f"3/4 Extracting crisp {'4K UHD' if uhd_4k else 'native HD'} storyboard frames...")
        frames = extract_frames_4k(
            video_path=video_path, duration=duration, chapters=chapters,
            transcript=transcript, frames_dir=frames_dir, every=every, max_frames=max_frames, uhd_4k=uhd_4k,
        )
        prompts = collect_real_prompts(transcript, links_info, extra_prompts)
        whats_added = extract_whats_added(meta, transcript, links_info, details_extra)

        pdf_filename = f"{base_name}.pdf"
        main_pdf = Path(out_pdf).resolve() if out_pdf else (root_dir / pdf_filename)
        bundle = {
            "meta": meta, "whats_added": whats_added, "links_info": links_info,
            "chapters": chapters, "prompts": prompts, "transcript": transcript,
            "frames": frames,
            "thumb_path": str(thumb_path) if (thumb_path and thumb_path.is_file()) else None,
        }

        log("4/4 Building full-width 4K editorial PDF...")
        build_clean_pdf(bundle, main_pdf)

        artifact_pdf = None
        if artifact_dir:
            art_dir = Path(artifact_dir)
            art_dir.mkdir(parents=True, exist_ok=True)
            artifact_pdf = art_dir / pdf_filename
            if artifact_pdf.resolve() != main_pdf.resolve():
                shutil.copy2(main_pdf, artifact_pdf)

        elapsed = round((datetime.now() - t0).total_seconds(), 2)
        result = {
            "status": "ok",
            "elapsed_sec": elapsed,
            "video_id": meta.get("id"),
            "title": meta.get("title"),
            "channel": meta.get("uploader") or meta.get("channel"),
            "duration": fmt_mmss(duration),
            "pdf_path": str(main_pdf),
            "artifact_pdf_path": str(artifact_pdf) if artifact_pdf else None,
            "frames_dir": str(frames_dir) if save_assets else None,
            "frames_count": len(frames),
            "links_count": len(links_info.get("links", [])),
            "comments_count": len(meta.get("comments") or []),
            "paragraphs_count": len(transcript.get("paragraphs") or []),
            "pdf_size_kb": round(main_pdf.stat().st_size / 1024.0, 1),
        }
        log(f"DONE in {elapsed}s -> {main_pdf} ({result['pdf_size_kb']} KB, {len(frames)} frames)")
        return result


def main():
    parser = argparse.ArgumentParser(description="4K Video Link to Clean Frame-by-Frame PDF Notes Engine")
    parser.add_argument("url", help="Video URL or local video path")
    parser.add_argument("--out", "-o", default=None, help="Output PDF path")
    parser.add_argument("--simple", action="store_true", help="Compact 12-frame quick PDF")
    parser.add_argument("--fast-hd", action="store_true", help="Use 1080p native instead of 4K UHD frame sharpening")
    parser.add_argument("--every", type=float, default=0.0, help="Extract 1 frame every N seconds")
    parser.add_argument("--max-frames", type=int, default=24, help="Max storyboard frames (default 24)")
    parser.add_argument("--comments", type=int, default=50, help="Max comments (default 50)")
    parser.add_argument("--lang", default="en,en-orig,hi", help="Caption language priority")
    parser.add_argument("--prompts-json", default=None, help="Optional JSON list of visually extracted prompts")
    parser.add_argument("--details-json", default=None, help="Optional JSON dict with sections of what is added in video")
    parser.add_argument("--save-assets", action="store_true", help="Also keep extracted 4K JPEG frames folder")
    parser.add_argument("--no-video", action="store_true", help="Skip downloading video / frame extraction")
    parser.add_argument("--cookies", default=None, help="Optional path to Netscape cookies.txt for yt-dlp")
    parser.add_argument("--artifact-dir", default=None, help="Copy final PDF into artifact folder")
    parser.add_argument("--json", action="store_true", help="Print JSON summary")
    args = parser.parse_args()

    try:
        res = run_pipeline(
            url=args.url, out_pdf=args.out, every=args.every,
            max_frames=12 if args.simple else args.max_frames,
            max_comments=args.comments, langs=args.lang,
            skip_video=args.no_video, prompts_json=args.prompts_json,
            details_json=args.details_json, save_assets=args.save_assets,
            uhd_4k=not args.fast_hd, cookies_file=args.cookies, artifact_dir=args.artifact_dir,
        )
        if args.json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
    except RuntimeError as exc:
        print(f"[video-notes] ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
