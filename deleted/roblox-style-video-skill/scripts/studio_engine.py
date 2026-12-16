#!/usr/bin/env python3
"""
Roblox Viral Video Studio — Universal Engine CLI (v2.3.0)
Bridges the Viral Storytelling Wizard (LINES.tsv, SHOTS.json, EDIT.json, Multi-TTS)
with the Local Three.js 3D Blocky Render Engine (story.json, render.mjs, bs.py)
and Google Flow 4s-6s Multi-Scene AI Video Production.

Commands:
  doctor                                Check Node, Python, numpy, FFmpeg, Chrome, 3D engine & SFX
  catalog                               List all 3D sets, presets, faces, poses, props, SFX & examples
  init <proj_dir> [options]             Scaffold a universal project workspace
  lines-to-story <lines.tsv> <out.json> Convert LINES.tsv into a render-ready 3D story.json
  lines-to-shots <lines.tsv> <out.json> Split LINES.tsv into 4s-6s Google Flow scenes (no 15s monoliths)
  deepx-pack <proj_dir> [options]       Build ready-to-run DeepX MCP payloads (DEEPX_FLOW_PACK.json)
  assemble-flow <proj_dir> --clips-dir  Trim, scale, caption & stitch downloaded Google Flow clips + mix.wav -> MP4
  tts-format <input> --engine <name>    Format script/LINES.tsv for Gemini/ElevenLabs/Cartesia/Sarvam/Edge/clean/all
  validate <proj_dir>                   Strict zero-mistake audit of story.json, LINES.tsv, SHOTS.json, EDIT.json & DEEPX_FLOW_PACK.json
  verify <proj_dir> [--video path.mp4]  Post-render QA gate (ffprobe streams, start/end audio, -14 LUFS, 6-frame strip)
"""
import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MASTER_STYLE_LOCK = (
    "3D blocky Roblox R6-style toy-block character animation, smooth glossy plastic surfaces, "
    "bright clean daylight Roblox Studio lighting, expressive 2D cartoon face decal, "
    "vibrant saturated colors, {ratio} framing, clean composition, zero text, no subtitles, no watermarks"
)

# 100% verified against engine/js/faces.js EXPRESSIONS
EMOTION_TO_EXPR = {
    "calm": "smile",
    "neutral": "blank",
    "smile": "smile",
    "grin": "grin",
    "happy": "happy",
    "laugh": "laugh",
    "excited": "grin",
    "smug": "smirk",
    "smirk": "smirk",
    "villain": "evil",
    "evil": "evil",
    "mischievous": "smirk",
    "panic": "scared",
    "scared": "scared",
    "terrified": "shock",
    "shock": "shock",
    "shocked": "shock",
    "surprised": "surprised",
    "angry": "angry",
    "furious": "furious",
    "sad": "sad",
    "cry": "cry",
    "tired": "sleepy",
    "sleepy": "sleepy",
    "asleep": "asleep",
    "yawn": "yawn",
    "confused": "sus",
    "sus": "sus",
    "nervous": "nervous",
    "strain": "strain",
    "cringe": "cringe",
    "dizzy": "dizzy",
    "proud": "proud",
    "love": "love",
    "cool": "cool",
    "wink": "wink",
    "disgust": "disgust",
    "dead": "dead",
    "talk": "talk",
}

BEAT_CAMERA_CYCLE = [
    {"on": "hero", "shot": "medium", "move": "ref-push"},
    {"on": "hero", "shot": "close", "move": "snap-zoom"},
    {"on": "hero", "shot": "full", "move": "ref-flyover"},
    {"on": "hero", "shot": "medium", "move": "ref-elevate"},
    {"on": "hero", "shot": "close", "move": "whip-push"},
]

FLOW_CAMERA_CYCLE = [
    "24mm wide low-angle dolly push-in establishing street, clean top negative space",
    "35mm medium fast tracking shot with subtle whip energy, subject centered",
    "85mm tight close-up reaction on expressive face decal, shallow depth of field",
    "24mm high-angle crane sweep revealing surroundings and scale",
    "50mm over-the-shoulder suspense push-in with dramatic rim light",
]

BEAT_SFX_MAP = {
    "hook": ("whoosh", 0.7),
    "rule": ("ding", 0.75),
    "twist": ("impact", 0.85),
    "reveal": ("ding", 0.75),
    "panic": ("alert", 0.7),
    "night": ("night_hit", 0.8),
    "day": ("day_chime", 0.7),
    "glitch": ("glitch", 0.75),
    "countdown": ("tick", 0.65),
    "climax": ("riser", 0.8),
    "punchline": ("boing", 0.75),
    "karma": ("applause", 0.65),
}

ENGAGEMENT_ROTATION = [
    "mind_burst",
    "rule_card",
    "brain_test_poll",
    "stat_counter",
    "red_alert_ticker",
    "kinetic_word_slam",
    "phone_notif",
    "vs_compare",
    "spotlight_arrow",
]

RATIO_DIMS = {
    "9:16": (720, 1280, 62, 0.72),
    "16:9": (1280, 720, 54, 0.84),
    "1:1": (1080, 1080, 58, 0.78),
}


def _clean_caption_text(text: str) -> str:
    """Remove leaked TTS tags (<gasp>, [pause], etc.) while preserving *highlight* markers."""
    s = re.sub(r"<[^>]+>|\[[^\]]*\]", " ", str(text or ""))
    return re.sub(r"  +", " ", s).strip()


def find_chrome():
    env_p = os.environ.get("CHROME_PATH")
    if env_p and Path(env_p).is_file():
        return env_p
    for cmd in [
        "google-chrome", "google-chrome-stable", "chromium",
        "chromium-browser", "chrome", "chrome-headless-shell", "headless_shell"
    ]:
        p = shutil.which(cmd)
        if p:
            return p
    for p in [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
    ]:
        if Path(p).is_file():
            return p
    for base in [
        Path.home() / ".cache/ms-playwright",
        Path.home() / ".cache/puppeteer",
        Path.home() / "Library/Caches/ms-playwright",
    ]:
        if base.is_dir():
            for f in base.rglob("*"):
                if f.is_file() and re.search(r"(chrome|headless_shell|chrome-headless-shell|Chromium)$", f.name):
                    return str(f)
    return None


def cmd_doctor(_args):
    print("=== Roblox Viral Video Studio — Universal Engine Doctor (v2.3.0) ===")
    checks = []
    checks.append(("Python 3", True, sys.version.split()[0]))
    try:
        import numpy as np  # noqa: F401
        checks.append(("NumPy", True, np.__version__))
    except ImportError:
        checks.append(("NumPy", False, "missing (pip install numpy)"))

    node = shutil.which("node")
    if node:
        ver = subprocess.run([node, "-v"], capture_output=True, text=True).stdout.strip()
        checks.append(("Node.js", True, ver))
    else:
        checks.append(("Node.js", False, "not found (Node 22+ needed for 3D render)"))

    ff = shutil.which("ffmpeg")
    fp = shutil.which("ffprobe")
    checks.append(("FFmpeg", bool(ff), ff or "not found"))
    checks.append(("FFprobe", bool(fp), fp or "not found (needed for verify)"))

    ch = find_chrome()
    checks.append(("Chrome/Chromium", bool(ch), ch or "not found (run bash scripts/setup.sh, or use `render.mjs browser`)"))

    req_scripts = ["cartesia_tts.py", "elevenlabs.py", "ai33_tts.py", "bs.py", "render.mjs", "split_shots.py"]
    missing_scripts = [s for s in req_scripts if not (ROOT / "scripts" / s).is_file()]
    checks.append((
        "Helper Scripts",
        not missing_scripts,
        ", ".join(req_scripts) if not missing_scripts else f"missing: {', '.join(missing_scripts)}",
    ))

    sfx_files = sorted((ROOT / "assets" / "sfx").glob("*.wav"))
    js_files = sorted((ROOT / "engine" / "js").glob("*.js"))
    examples = sorted([p.name for p in (ROOT / "examples").iterdir() if p.is_dir()])
    refs = sorted([p.name for p in (ROOT / "references").glob("*.md")])

    checks.append(("3D Engine JS Modules", len(js_files) >= 8, f"{len(js_files)} modules in engine/js/"))
    checks.append(("Vendored Three.js", (ROOT / "engine" / "vendor" / "three.module.js").exists(), "three.module.js"))
    checks.append(("SFX Library", len(sfx_files) >= 30, f"{len(sfx_files)} .wav files in assets/sfx/"))
    checks.append(("Reference Guides", len(refs) >= 5, f"{len(refs)} guides + STYLES.md + VOICE_ENGINES.md"))
    checks.append(("Example Projects", len(examples) >= 3, ", ".join(examples)))

    ok_count = 0
    for name, ok, detail in checks:
        tag = "[ OK ]" if ok else "[WARN]"
        if ok:
            ok_count += 1
        print(f"  {tag} {name:<22} {detail}")
    print(f"\nSummary: {ok_count}/{len(checks)} checks passed. Package root: {ROOT}")


def _extract_engine_catalog():
    """Parse exact sets, spots, presets, expressions, actions, props, camera moves, icons & SFX from engine JS."""
    js_dir = ROOT / "engine" / "js"
    raw_sfx = {p.stem for p in (ROOT / "assets" / "sfx").glob("*.wav")}
    sfx_all = set(raw_sfx) | {re.sub(r"_\d+$", "", s) for s in raw_sfx}
    cat = {
        "sets": {},
        "presets": set(),
        "expressions": set(),
        "actions": set(),
        "props": set(),
        "icons": set(),
        "moves": set(),
        "recipes": set(),
        "transitions": set(),
        "sfx": sfx_all,
    }
    sets_txt = (js_dir / "sets.js").read_text(encoding="utf-8", errors="ignore")
    sets_block_m = re.search(r"export const SETS\s*=\s*\{(.*)\n\};", sets_txt, re.S)
    sets_body = sets_block_m.group(1) if sets_block_m else sets_txt
    set_headers = [
        m for m in re.finditer(r"^\s{2}([a-zA-Z0-9_]+)\s*\([^)]*\)\s*\{", sets_body, re.M)
        if m.group(1) not in ("for", "if", "while", "switch", "catch", "function")
    ]
    for idx, hm in enumerate(set_headers):
        sname = hm.group(1)
        start = hm.end()
        end = set_headers[idx + 1].start() if idx + 1 < len(set_headers) else len(sets_body)
        blk = sets_body[start:end]
        spots = set()
        # Match spots: { ... } or const spots = { ... } by balanced braces
        for sm in re.finditer(r"(?:const\s+spots\s*=|spots\s*:)\s*\{", blk):
            i = sm.end()
            depth = 1
            while i < len(blk) and depth > 0:
                if blk[i] == "{":
                    depth += 1
                elif blk[i] == "}":
                    depth -= 1
                i += 1
            sp_body = blk[sm.end():i - 1]
            spots.update(re.findall(r"([a-zA-Z0-9_]+)\s*:\s*\{", sp_body))
        for dm in re.finditer(r"spots\['([a-zA-Z0-9_]+)'\s*\+", blk):
            pref = dm.group(1)
            for k in range(1, 7):
                spots.add(f"{pref}{k}")
        cat["sets"][sname] = spots

    chars_txt = (js_dir / "characters.js").read_text(encoding="utf-8", errors="ignore")
    pr_m = re.search(r"export const PRESETS\s*=\s*\{(.*?)\n\};", chars_txt, re.S)
    if pr_m:
        cat["presets"].update(re.findall(r"^\s{2}([a-zA-Z0-9_]+)\s*:", pr_m.group(1), re.M))

    faces_txt = (js_dir / "faces.js").read_text(encoding="utf-8", errors="ignore")
    ex_m = re.search(r"export const EXPRESSIONS\s*=\s*\{(.*?)\n\};", faces_txt, re.S)
    if ex_m:
        cat["expressions"].update(re.findall(r"^\s{2}([a-zA-Z0-9_]+)\s*:", ex_m.group(1), re.M))

    poses_txt = (js_dir / "poses.js").read_text(encoding="utf-8", errors="ignore")
    ac_m = re.search(r"export const ACTIONS\s*=\s*\{(.*?)\n\};", poses_txt, re.S)
    if ac_m:
        cat["actions"].update(re.findall(r"^\s{2}([a-zA-Z0-9_]+)\s*:", ac_m.group(1), re.M))
    cat["actions"].update(["walk", "run", "sneak", "move", "slide", "turn", "sit", "stand", "lie", "idle", "float", "appear", "vanish", "hide", "show", "expr"])

    props_txt = (js_dir / "props.js").read_text(encoding="utf-8", errors="ignore")
    p_m = re.search(r"export const PROPS\s*=\s*\{(.*?)\n\};", props_txt, re.S)
    if p_m:
        cat["props"].update(re.findall(r"^\s{2}([a-zA-Z0-9_]+)\s*\(", p_m.group(1), re.M))
    cat["props"].update(re.findall(r"PROPS\.([a-zA-Z0-9_]+)\s*=", props_txt))

    ov_txt = (js_dir / "overlays.js").read_text(encoding="utf-8", errors="ignore")
    ic_m = re.search(r"export const ICONS\s*=\s*\[([^\]]+)\]", ov_txt)
    if ic_m:
        cat["icons"].update(re.findall(r"'([^']+)'", ic_m.group(1)))

    eng_txt = (js_dir / "engine.js").read_text(encoding="utf-8", errors="ignore")
    mv_m = re.search(r"const MOVE_AMOUNT\s*=\s*\{(.*?)\};", eng_txt, re.S)
    if mv_m:
        cat["moves"].update(re.findall(r"['\"]?([a-zA-Z0-9_-]+)['\"]?\s*:", mv_m.group(1)))
    cat["moves"].add("drift")
    for rc_m in re.finditer(r"['\"]([a-zA-Z0-9_-]+)['\"]\s*:\s*\[", eng_txt):
        cat["recipes"].add(rc_m.group(1))
    tr_m = re.search(r"const TRANS2\s*=\s*\{([^}]+)\}", eng_txt)
    if tr_m:
        cat["transitions"].update(re.findall(r"['\"]?([a-zA-Z0-9_-]+)['\"]?\s*:", tr_m.group(1)))
    cat["transitions"].update(["cut", "flash", "fade", "zoom", "whip", "glitch"])
    return cat


def cmd_catalog(_args):
    cat = _extract_engine_catalog()
    print("=== Roblox Viral Video Studio — Asset & Engine Catalog (v2.3.0) ===")
    print(f"\n[1] Sound Effects ({len(cat['sfx'])}):")
    print("    " + ", ".join(sorted(cat["sfx"])))
    examples = sorted(p.name for p in (ROOT / "examples").iterdir() if p.is_dir())
    print(f"\n[2] Bundled Example Projects ({len(examples)}):")
    print("    " + ", ".join(examples))
    print("\n[3] 3D Engine Extraordinary Motion Graphics (`story.json` `fx`):")
    print("    mind (electric brain), stat (Bento count-up), poll/callout (live-bar quiz), ticker/alert (hazard bar),")
    print("    countdown (shockwave timer), kinetic (starry/comic card), arrow (target reticle),")
    print("    speedlines (anime action lines), shockwave (chromatic ring), rule (glass rule card), vs (split compare), notif (push alert)")
    print("\n[4] DeepX Google Flow Automation (4s-6s Reference-Locked Workflow):")
    print("    Tools: deepx_check_login -> deepx_auto_character_pipeline -> deepx_generate -> deepx_job_status")
    print("    CLI:   `deepx-pack`, `assemble-flow` (stitch + animated ASS captions + -14 LUFS mix), `verify`")
    print("\n[5] Voice AI Engines Supported (VOICE_ENGINES.md):")
    print("    google-ai-studio (gemini), elevenlabs, ai33.pro (fish-audio), cartesia, sarvam, edge-tts, openai, kokoro, playht")
    print(f"\n[6] 3D Sets ({len(cat['sets'])}), Props ({len(cat['props'])}), Actions ({len(cat['actions'])}), Expressions ({len(cat['expressions'])}):")
    print("    Sets:        " + ", ".join(sorted(cat["sets"])))
    print("    Props:       " + ", ".join(sorted(cat["props"])))
    print("    Actions:     " + ", ".join(sorted(cat["actions"])))
    print("    Expressions: " + ", ".join(sorted(cat["expressions"])))
    print("\n[7] References:")
    for md in sorted((ROOT / "references").glob("*.md")):
        print(f"    references/{md.name}")
    print("    STYLES.md, VOICE_ENGINES.md")


def _read_tsv_rows(lines_path: Path):
    rows = []
    with lines_path.open("r", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            raw_txt = (r.get("spoken_text") or "").strip()
            txt = _clean_caption_text(raw_txt)
            if not txt:
                continue
            try:
                s0 = float(r.get("start_s")) if r.get("start_s") not in (None, "") else None
                s1 = float(r.get("end_s")) if r.get("end_s") not in (None, "") else None
            except ValueError:
                s0, s1 = None, None
            dur = (s1 - s0) if (s0 is not None and s1 is not None and s1 > s0) else max(1.4, len(txt.split()) * 0.36)
            rows.append({
                "line_id": (r.get("line_id") or f"L{len(rows)+1:02d}").strip(),
                "start_s": s0,
                "end_s": s1,
                "dur": dur,
                "beat": (r.get("beat_tag") or "").strip().lower(),
                "text": txt,
                "raw_text": raw_txt,
                "emotion": (r.get("voice_emotion") or "neutral").strip().lower(),
            })
    if not rows:
        raise ValueError(f"No valid spoken lines found in {lines_path}")
    cur = 0.0
    for row in rows:
        if row["start_s"] is None:
            row["start_s"] = round(cur, 2)
            row["end_s"] = round(cur + row["dur"], 2)
        cur = row["end_s"]
    return rows


def _pick_engagement_design(beat: str, idx: int, last_design: str):
    if "hook" in beat:
        cand = "mind_burst"
    elif "rule" in beat:
        cand = "rule_card"
    elif "countdown" in beat:
        cand = "countdown_ring"
    elif "panic" in beat or "alert" in beat or "night" in beat:
        cand = "red_alert_ticker"
    elif "twist" in beat or "climax" in beat:
        cand = "kinetic_word_slam"
    elif "reveal" in beat:
        cand = "stat_counter"
    elif "vs" in beat or "compare" in beat:
        cand = "vs_compare"
    elif "notif" in beat:
        cand = "phone_notif"
    elif "setup" in beat:
        cand = "brain_test_poll"
    else:
        cand = ENGAGEMENT_ROTATION[idx % len(ENGAGEMENT_ROTATION)]
    if cand == last_design:
        cand = ENGAGEMENT_ROTATION[(ENGAGEMENT_ROTATION.index(cand) + 1) % len(ENGAGEMENT_ROTATION)] if cand in ENGAGEMENT_ROTATION else "spotlight_arrow"
    return cand


def _engagement_fx_for_line(design: str, text: str, idx: int):
    clean = re.sub(r"[*_]", "", text).strip()
    strip_chars = '.,!?।॥"\'“”'
    short_words = [w.strip(strip_chars) for w in clean.split()[:3] if w.strip(strip_chars)]
    headline = " ".join(short_words).upper() or "WAIT WHAT?!"
    if design == "mind_burst":
        return {"mind": {"text": headline if len(headline) <= 18 else "WAIT WHAT?!", "sub": "THINK ABOUT IT"}, "at": 0.05, "dur": 1.6}
    if design == "rule_card":
        return {"rule": {"tag": "TOWN RULE", "text": headline if len(headline) <= 24 else "ONE STRANGE RULE", "sub": "DON'T BREAK IT"}, "at": 0.05, "dur": 1.8}
    if design == "brain_test_poll":
        fallback_qs = ["WOULD YOU TRY?", "SMART OR RISKY?", "WHAT WOULD YOU DO?"]
        q = clean[:32].rstrip("., ") if len(clean) <= 32 else fallback_qs[idx % len(fallback_qs)]
        return {"callout": {"kicker": "TEST YOUR BRAIN", "text": q, "choices": ["YES", "NO"], "pick": idx % 2}, "at": 0.05, "dur": 1.9}
    if design == "stat_counter":
        return {"stat": {"from": 0, "to": 99 if idx % 2 == 0 else 10, "suffix": "%" if idx % 2 == 0 else "x", "label": "RISK LEVEL"}, "at": 0.05, "dur": 1.7}
    if design == "red_alert_ticker":
        return {"ticker": {"tag": "WARNING", "text": headline}, "at": 0.05, "dur": 1.5}
    if design == "countdown_ring":
        return {"countdown": {"from": 3, "label": "ACT FAST"}, "at": 0.0, "dur": 1.5}
    if design == "kinetic_word_slam":
        return {"kinetic": {"words": short_words or ["NO", "WAY!"], "style": "starry" if idx % 2 == 0 else "comic"}, "at": 0.0, "dur": 1.1}
    if design == "phone_notif":
        return {"notif": {"app": "TOWN ALERT", "text": clean[:34] or "SOMETHING CHANGED", "icon": "exclaim"}, "at": 0.05, "dur": 1.7}
    if design == "vs_compare":
        return {"vs": {"left": "NORMAL", "right": "CHAOS"}, "at": 0.05, "dur": 1.5}
    return {"arrow": {"to": "hero", "label": "WATCH HIM"}, "at": 0.05, "dur": 1.4}


def _convert_lines_to_flow_shots(
    lines_path: Path,
    out_path: Path,
    title: str = "Blocky Viral Short",
    ratio: str = "9:16",
    lang: str = "en",
    min_sec: float = 4.0,
    target_sec: float = 5.0,
    max_sec: float = 6.0,
    video_model: str = "Omni Flash 1.2",
):
    rows = _read_tsv_rows(lines_path)
    if max_sec > 6.0:
        max_sec = 6.0  # Hard Google Flow pacing cap (never 10s-15s monoliths)

    groups = []
    cur_group = []
    cur_dur = 0.0
    for r in rows:
        if cur_group and (cur_dur + r["dur"] > max_sec or (cur_dur >= target_sec and len(cur_group) >= 2)):
            groups.append(cur_group)
            cur_group = [r]
            cur_dur = r["dur"]
        else:
            cur_group.append(r)
            cur_dur += r["dur"]
    if cur_group:
        if len(groups) > 0 and cur_dur < min_sec * 0.6 and (sum(x["dur"] for x in groups[-1]) + cur_dur) <= max_sec:
            groups[-1].extend(cur_group)
        else:
            groups.append(cur_group)

    style_lock = MASTER_STYLE_LOCK.format(ratio=ratio)
    is_veo = "veo" in video_model.lower()
    shots = []
    last_design = ""
    total_g = len(groups)
    for idx, grp in enumerate(groups):
        t0 = grp[0]["start_s"]
        raw_dur = sum(x["dur"] for x in grp)
        dur_s = int(max(min_sec, min(max_sec, round(raw_dur))))
        if is_veo:
            dur_s = 4 if dur_s <= 5 else 6  # Veo 3.1 only accepts 4, 6, 8s (never 5s)
        t1 = round(t0 + dur_s, 2)
        vo_text = " ".join(x["text"] for x in grp)
        beat = grp[0]["beat"] or "beat"
        emo = grp[0]["emotion"]
        prog = idx / max(1, total_g - 1)
        lighting = "High-contrast deep indigo 2AM night lighting with dramatic rim light" if ("night" in beat or "twist" in beat or 0.35 <= prog <= 0.78) else "Bright clean daylight Roblox Studio lighting"
        cam = FLOW_CAMERA_CYCLE[idx % len(FLOW_CAMERA_CYCLE)]
        design = _pick_engagement_design(beat, idx, last_design)
        last_design = design
        face_map = {"panic": "Wide-Mouthed Panic", "scared": "Wide-Mouthed Panic", "shock": "Shocked / Brain-Melt", "shocked": "Shocked / Brain-Melt", "smug": "Smug / Villain Grin", "villain": "Smug / Villain Grin"}
        face_decal = face_map.get(emo, "Calm / Default" if emo in ("calm", "neutral", "smile") else "Wide-Mouthed Panic")

        sfx_name = "whoosh"
        for k, (sn, _) in BEAT_SFX_MAP.items():
            if k in beat:
                sfx_name = sn
                break

        sub_cuts = []
        sub_t = 0.0
        for j, line in enumerate(grp):
            sub_cuts.append({
                "at_s": round(sub_t, 2),
                "line": line["text"],
                "edit_move": "whip-cut + 1.12x punch-in" if j % 2 else "jump-cut + dynamic camera push",
            })
            sub_t += min(2.2, line["dur"])

        clean_line = re.sub(r"[*_]", "", grp[0]["text"]).strip()
        handles = ["hero"]
        if any(k in vo_text.lower() for k in ("mayor", "boss", "rival", "teacher", "guard", "cop", "king")):
            handles.append("rival")
        handle_str = " and ".join(f"@{h}" for h in handles)
        prompt = (
            f"Scene {idx+1} ({dur_s}s clip, 1 focused action): {handle_str} blocky Roblox R6 character with {face_decal} face decal "
            f"acting out '{clean_line[:75]}', {cam}, {lighting}, {style_lock}"
        )
        shots.append({
            "scene_id": f"GF_{idx+1:02d}",
            "beat": idx + 1,
            "duration_s": dur_s,
            "time": f"{t0:.1f}s-{t1:.1f}s",
            "beat_tag": beat,
            "character_handles": handles,
            "voiceover": vo_text,
            "face_decal": face_decal,
            "camera": cam,
            "lighting": lighting,
            "motion_graphic_overlay": design,
            "video_model": video_model,
            "alt_video_model": "Veo 3.1 - Lite" if "Omni" in video_model else "Omni Flash 1.2",
            "quality": "1080p",
            "sub_cuts": sub_cuts,
            "prompt": prompt,
            "sfx": sfx_name,
        })

    data = {
        "title": title,
        "ratio": ratio,
        "language": lang,
        "google_flow_policy": {
            "scene_split_seconds": [4, 6] if is_veo else [int(min_sec), int(target_sec), int(max_sec)],
            "max_clip_duration_s": int(max_sec),
            "forbid_single_15s_generation": True,
            "editing_rhythm": "Cut every 1.5-2.5s across 4s-6s Google Flow scenes; layer 2D motion graphics and one-word captions in post.",
        },
        "deepx": {
            "default_video_model": video_model,
            "alt_video_model": "Veo 3.1 - Lite",
            "default_image_model": "Nano Banana 2.1",
            "quality": "1080p",
            "max_items_per_agent_batch": 24,
            "character_handles": ["hero", "rival"],
            "reference_locking": True,
            "recommended_mcp_flow": [
                "deepx_check_login",
                "deepx_auto_character_pipeline",
                "deepx_generate",
                "deepx_job_status",
            ],
        },
        "style_lock": style_lock,
        "shots": shots,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(shots)


def cmd_init(args):
    proj = Path(args.project).resolve()
    for sub in ["audio", "build", "out"]:
        (proj / sub).mkdir(parents=True, exist_ok=True)

    title = args.title or proj.name.replace("-", " ").title()
    ratio = args.ratio
    lang = args.lang

    env_example = proj / ".env.example"
    if not env_example.exists():
        env_example.write_text(
            "# Copy to .env and fill only the keys you use (never commit .env)\n"
            "AI33_API_KEY=\n"
            "AI33_VOICE_ID=fishaudio_\n"
            "ELEVENLABS_API_KEY=\n"
            "CARTESIA_API_KEY=\n"
            "GEMINI_API_KEY=\n",
            encoding="utf-8"
        )

    lines_tsv = proj / "LINES.tsv"
    if not lines_tsv.exists():
        lines_tsv.write_text(
            "line_id\tstart_s\tend_s\tbeat_tag\tspoken_text\tvoice_emotion\n"
            "L01\t0.0\t2.2\thook\tIn this town, there is only one *rule.*\tcalm\n"
            "L02\t2.2\t4.6\tsetup\tEvery time you lie, your legs grow *ten centimeters.*\texcited\n"
            "L03\t4.6\t7.2\tnight\tAt 2 AM, I told the *biggest* lie of my life.\tpanic\n"
            "L04\t7.2\t9.6\tcountdown\tThree seconds later, my roof *exploded.*\tshock\n"
            "L05\t9.6\t12.4\ttwist\tNow my head is literally *touching the clouds.*\tshock\n"
            "L06\t12.4\t15.0\treveal\tAnd 99% of people would *fail* this test.\tsmug\n",
            encoding="utf-8"
        )

    bible = proj / "CHARACTER_BIBLE.md"
    if not bible.exists():
        bible_lock = MASTER_STYLE_LOCK.format(ratio=ratio)
        bible.write_text(
            f"# Character & Location Consistency Bible — {title}\n\n"
            f"- **Aspect Ratio:** `{ratio}` | **Language:** `{lang}` | **Engine Mode:** `{args.mode}`\n"
            f"- **Google Flow Clip Rule:** Strictly **4s, 5s, or 6s per scene** (never generate a single 15s clip).\n"
            f"- **DeepX Reference Policy:** Generate and lock character portraits first via `Nano Banana 2.1`, wait 100% completion, then reference `@hero` / `@rival` across all `SHOTS.json` scenes.\n"
            f"- **Master Style Lock:** `{bible_lock}`\n\n"
            "## Characters (Max 3 — DeepX `@handles`)\n"
            "1. **`@hero` (`hero`)**: Blocky Roblox R6 kid, bright green striped sweater, red cap, blue denim pants, yellow glossy plastic skin.\n"
            f"   - *Reference Sheet Prompt:* `Character turnaround reference portrait of @hero blocky Roblox R6 kid in bright green striped shirt and red baseball cap, front 3/4 view on solid light gray studio backdrop, neutral smile face decal, {bible_lock}`\n"
            "2. **`@rival` (`rival`)**: Blocky Roblox R6 character, dark tailored suit, sunglasses, smug grin face decal.\n"
            f"   - *Reference Sheet Prompt:* `Character turnaround reference portrait of @rival blocky Roblox R6 villain in dark charcoal suit and glossy black sunglasses, front 3/4 view on solid light gray studio backdrop, smug grin face decal, {bible_lock}`\n\n"
            "## Face Decal Moods (Swap Every 2-3 Seconds)\n"
            "- `Calm / Default` · `Wide-Mouthed Panic` · `Smug / Villain Grin` · `Shocked / Brain-Melt`\n",
            encoding="utf-8"
        )

    shots_json = proj / "SHOTS.json"
    if not shots_json.exists():
        _convert_lines_to_flow_shots(lines_tsv, shots_json, title=title, ratio=ratio, lang=lang)

    edit_json = proj / "EDIT.json"
    if not edit_json.exists():
        edit_data = {
            "title": title,
            "subtitles": {
                "words_per_frame": "1-3",
                "mode": "word",
                "design": "glow",
                "font": "InterDisplay-Black",
                "color": "#FFFFFF",
                "highlight": "#FFDC1F",
                "stroke": "#000000",
                "position": "center-safe",
            },
            "engagement_motion_graphics": [
                {"at_s": 0.2, "duration_s": 1.6, "design": "mind_burst", "headline": "ONE RULE", "sub": "DON'T LIE", "sfx": "sparkle"},
                {"at_s": 5.0, "duration_s": 1.5, "design": "red_alert_ticker", "tag": "2:00 AM", "headline": "RULE BROKEN", "sfx": "alert"},
                {"at_s": 9.8, "duration_s": 1.2, "design": "kinetic_word_slam", "words": ["CLOUD", "HEIGHT!"], "background": "purple-starry-gradient", "sfx": "whoosh"},
                {"at_s": 12.5, "duration_s": 1.7, "design": "stat_counter", "from": 0, "to": 99, "suffix": "%", "label": "FAILED THIS TEST", "sfx": "ding"},
            ],
            "music_arc": {
                "act_1": "quirky-upbeat",
                "act_2": "tense-ticking-synth",
                "act_3": "triumphant-comedic-sting",
            },
        }
        edit_json.write_text(json.dumps(edit_data, indent=2) + "\n", encoding="utf-8")

    story_json = proj / "story.json"
    if not story_json.exists():
        _convert_lines_to_story(lines_tsv, story_json, title=title, ratio=ratio)

    print(f"Initialized universal studio project at: {proj} (ratio={ratio})")
    for f in ["story.json", "LINES.tsv", "SHOTS.json", "EDIT.json", "CHARACTER_BIBLE.md", ".env.example"]:
        print(f"  + {f}")


def _convert_lines_to_story(lines_path: Path, out_path: Path, title: str = "Blocky Viral Short", set_name: str = "city", ratio: str = "9:16"):
    rows = _read_tsv_rows(lines_path)
    w, h, cap_size, cap_y = RATIO_DIMS.get(ratio, RATIO_DIMS["9:16"])
    shots = []
    total = len(rows)
    last_design = ""
    last_fx_idx = -99
    emo_action = {
        "happy": "victory",
        "excited": "jump",
        "smug": "nod",
        "villain": "dab",
        "evil": "dab",
        "panic": "tremble",
        "nervous": "tremble",
        "scared": "shockjump",
        "terrified": "shockjump",
        "surprised": "startle",
        "shock": "mindblown",
        "shocked": "mindblown",
        "angry": "stomp",
        "furious": "slam",
        "confused": "shrug",
        "sad": "headshake",
        "cry": "cry",
        "laugh": "laugh",
        "sleepy": "yawn",
        "proud": "flex",
    }
    for idx, row in enumerate(rows):
        text = row["text"]
        beat = row["beat"]
        emo = row["emotion"]
        expr = EMOTION_TO_EXPR.get(emo, "smile")

        progress = idx / max(1, total - 1)
        if "night" in beat or "twist" in beat or (0.35 <= progress <= 0.78 and "day" not in beat):
            mood = "night"
        else:
            mood = "day"

        cam = {"on": "hero", "shot": "full", "move": "ref-drone-descend"} if idx == 0 else dict(BEAT_CAMERA_CYCLE[idx % len(BEAT_CAMERA_CYCLE)])

        fx = []
        for k, (sfx_name, gain) in BEAT_SFX_MAP.items():
            if k in beat:
                fx.append({"sfx": sfx_name, "at": 0.0, "gain": gain})
                if k in ("twist", "panic", "climax"):
                    fx.append({"punch": 0.16, "at": 0.05})
                    fx.append({"speedlines": {"alpha": 0.45}, "at": 0.05, "dur": 0.75})
                if k in ("twist", "climax"):
                    fx.append({"shockwave": "hero", "at": 0.08, "dur": 0.5})
                break

        wants_card = idx == 0 or idx == total - 1 or any(k in beat for k in ("hook", "rule", "countdown", "twist", "climax", "reveal", "panic", "vs", "notif"))
        if wants_card and (idx == 0 or idx - last_fx_idx >= 2):
            design = _pick_engagement_design(beat, idx, last_design)
            last_design = design
            last_fx_idx = idx
            fx.append(_engagement_fx_for_line(design, text, idx))
            if design not in ("kinetic_word_slam", "spotlight_arrow") and cam.get("shot") in ("medium", "close", "extreme"):
                cam["shot"] = "full"

        hero_spec = {"spot": "sidewalk" if set_name == "city" else "center", "expr": expr}
        act = emo_action.get(emo)
        if act:
            hero_spec["do"] = [{"do": act, "at": 0.12}]
            if act in ("jump", "backflip", "flip", "shockjump", "startle", "levitate") and cam.get("shot") in ("close", "extreme"):
                cam["shot"] = "full"

        shot = {
            "id": row["line_id"] or f"S{idx+1:02d}",
            "set": set_name,
            "mood": mood,
            "lines": [text],
            "cast": {
                "hero": hero_spec,
            },
            "camera": cam,
        }
        if idx > 0 and ("twist" in beat or "climax" in beat):
            shot["in"] = "whip-left" if idx % 2 else "zoomthrough"
        if set_name == "city" and mood == "day":
            shot["extras"] = {"walkers": 4}
        if fx:
            shot["fx"] = fx
        shots.append(shot)

    story = {
        "title": title,
        "logline": rows[0]["text"],
        "fps": 30,
        "width": w,
        "height": h,
        "style": {
            "cameraSpeed": 0.6,
            "saturate": 1.18,
            "progress": True,
            "caption": {
                "mode": "word",
                "design": "glow",
                "size": cap_size,
                "y": cap_y
            }
        },
        "cast": {
            "hero": {"preset": "kid"},
            "rival": {"preset": "mayor", "expr": "smirk"}
        },
        "shots": shots
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(story, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(shots)


def cmd_lines_to_story(args):
    count = _convert_lines_to_story(
        Path(args.lines),
        Path(args.output),
        title=args.title or "Blocky Viral Short",
        set_name=args.set_name,
        ratio=args.ratio,
    )
    print(f"Converted {count} lines from {args.lines} -> {args.output} (set={args.set_name}, ratio={args.ratio}, extraordinary animations injected)")


def cmd_lines_to_shots(args):
    count = _convert_lines_to_flow_shots(
        Path(args.lines),
        Path(args.output),
        title=args.title or "Blocky Viral Short",
        ratio=args.ratio,
        lang=args.lang,
        min_sec=args.min_sec,
        target_sec=args.target_sec,
        max_sec=args.max_sec,
        video_model=args.video_model,
    )
    print(f"Split {args.lines} into {count} Google Flow scenes ({args.min_sec:.0f}-{args.max_sec:.0f}s each, zero 15s monoliths) -> {args.output}")


def _read_script_lines(path: Path):
    if path.suffix.lower() == ".tsv":
        with path.open("r", encoding="utf-8") as f:
            return [r["spoken_text"].strip() for r in csv.DictReader(f, delimiter="\t") if (r.get("spoken_text") or "").strip()]
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def _format_for_engine(lines, engine: str) -> str:
    joined = "\n".join(lines)
    if engine == "gemini":
        out = re.sub(r"[\[\(]\s*(gasp|chuckle|sigh|breath|laugh)\s*[\]\)]", r"<\1>", joined, flags=re.I)
        out = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", out)
        out = re.sub(r"  +", " ", out).strip()
        return (
            "### Google AI Studio (Gemini Flash TTS)\n"
            "**Style Box Cue:** Fast-paced, energetic young storyteller, playful suspense, crisp dramatic pauses before twists.\n\n"
            f"{out}\n"
        )
    if engine == "elevenlabs":
        out = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", joined)
        out = out.replace("...", ' <break time="0.4s"/> ')
        return (
            "### ElevenLabs (v2 / v3)\n"
            "**Settings:** Stability 40% | Similarity 75% | Style 30% | Speed 1.08x\n\n"
            f"{out}\n"
        )
    if engine == "cartesia":
        out = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", joined)
        return (
            "### Cartesia AI (Sonic)\n"
            '**Config:** speed="fast" (1.08) | emotions: positivity:high, surprise:high, curiosity:high\n\n'
            f"{out}\n"
        )
    if engine in ("sarvam", "edge"):
        label = "Sarvam AI (Bulbul v2 — Natural Hindi/Hinglish/Indic)" if engine == "sarvam" else "Edge-TTS (Free Unlimited Batch Narration)"
        out = re.sub(r"<[^>]+>|\[[^\]]*\]|\([^)]*\)", "", joined)
        out = re.sub(r"  +", " ", out).strip()
        return (
            f"### {label}\n"
            "**Formatting:** Clean punctuation-driven narration with zero inline markup.\n\n"
            f"{out}\n"
        )
    out = re.sub(r"<[^>]+>|\[[^\]]*\]|\([^)]*\)", "", joined)
    out = re.sub(r"  +", " ", out).strip()
    return (
        "### Clean Narration (Edge-TTS / Sarvam AI / OpenAI TTS / ai33.pro Fish Audio / PlayHT)\n"
        "**Formatting:** Zero markup tags, punctuation-driven pacing.\n\n"
        f"{out}\n"
    )


def cmd_tts_format(args):
    lines = _read_script_lines(Path(args.input))
    if args.engine == "all":
        blocks = [_format_for_engine(lines, e) for e in ["gemini", "elevenlabs", "cartesia", "sarvam", "clean"]]
        result = "\n---\n\n".join(blocks)
    else:
        result = _format_for_engine(lines, args.engine)
    if args.out:
        out_p = Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(result, encoding="utf-8")
        print(f"Wrote formatted TTS script ({args.engine}) to {out_p}")
    else:
        print(result)


def _slug(s: str) -> str:
    return re.sub(r"[^\w-]+", "_", (s or "short")).strip("_").lower() or "short"


def _is_low_ram(flag: bool = False) -> bool:
    if flag or Path("/data/data/com.termux").exists():
        return True
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("MemTotal:"):
                return int(line.split()[1]) <= 5767168
    except Exception:
        pass
    return False


def _natural_key(p: Path):
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", p.name)]


def _extract_bible_characters(proj: Path, ratio: str, style_lock: str):
    bible = proj / "CHARACTER_BIBLE.md"
    chars = []
    if bible.exists():
        lines = bible.read_text(encoding="utf-8", errors="ignore").splitlines()
        for i, ln in enumerate(lines):
            m = re.match(r"^\s*\d+\.\s*\*\*`@?([a-zA-Z0-9_]+)`[^*]*\*\*:\s*(.+)$", ln)
            if not m:
                continue
            name, desc = m.group(1), m.group(2).strip()
            ref_p = None
            if i + 1 < len(lines):
                rm = re.search(r"`([^`]+)`", lines[i + 1])
                if rm and "Reference Sheet Prompt" in lines[i + 1]:
                    ref_p = rm.group(1)
            chars.append({
                "name": name,
                "type": "character",
                "prompt": ref_p or f"Character turnaround reference portrait of @{name}: {desc}, front 3/4 view on clean neutral backdrop, {style_lock}",
            })
    if not chars:
        chars.append({
            "name": "hero",
            "type": "character",
            "prompt": f"Character turnaround reference portrait of @hero blocky Roblox R6 kid in green striped shirt and red cap, front 3/4 view on solid light gray studio backdrop, neutral face decal, {style_lock}",
        })
    return chars


def _map_pipeline_video_model(video_model: str) -> str:
    vm = (video_model or "").lower()
    if "lite" in vm:
        return "veo-lite"
    if "quality" in vm:
        return "veo-quality"
    return "veo-omni"


def _normalize_generate_video_model(video_model: str) -> str:
    vm = (video_model or "").strip()
    low = vm.lower()
    if low == "veo-lite" or ("veo" in low and "lite" in low):
        return "Veo 3.1 - Lite"
    if low == "veo-quality" or ("veo" in low and "quality" in low):
        return "Veo 3.1 - Quality"
    if low in ("veo-omni", "omni", "omni-flash", ""):
        return "Omni Flash 1.2"
    return vm


def cmd_deepx_pack(args):
    proj = Path(args.project).resolve()
    shots_p = proj / "SHOTS.json"
    lines_p = proj / "LINES.tsv"
    gen_video_model = _normalize_generate_video_model(args.video_model)
    if not shots_p.exists():
        if not lines_p.exists():
            sys.exit(f"Missing both {shots_p} and {lines_p}")
        _convert_lines_to_flow_shots(lines_p, shots_p, video_model=gen_video_model)
    sdata = json.loads(shots_p.read_text(encoding="utf-8"))
    shots = sdata.get("shots", [])
    if not shots:
        sys.exit(f"{shots_p} has 0 shots")

    ratio = sdata.get("ratio", "9:16")
    title = sdata.get("title", proj.name)
    slug = _slug(title)
    style_lock = sdata.get("style_lock") or MASTER_STYLE_LOCK.format(ratio=ratio)
    chars = _extract_bible_characters(proj, ratio, style_lock)
    char_names = [c["name"] for c in chars]
    prompts = [sh["prompt"] for sh in shots if sh.get("prompt")]
    batches = [prompts[i:i + 24] for i in range(0, len(prompts), 24)]
    durations = [int(sh.get("duration_s", 5)) for sh in shots]
    avg_dur = max(4, min(6, round(sum(durations) / max(1, len(durations)))))
    if "veo" in gen_video_model.lower():
        avg_dur = 4 if avg_dur <= 5 else 6  # Veo 3.1 strictly allows 4, 6, or 8s

    gen_payload = {
        "media_type": "video",
        "prompts": prompts,
        "duration": avg_dur,
        "aspect_ratio": ratio,
        "quality": args.quality,
        "resolution": args.quality,
        "video_model": gen_video_model,
        "image_model": args.image_model,
        "character_names": char_names,
        "hero_references": char_names[:1],
        "style_lock": style_lock,
        "max_per_part": 24,
        "autopilot": True,
        "auto_fallback": True,
        "download": True,
        "download_folder": f"deepx_renders/{slug}",
    }
    if args.mode:
        gen_payload["generation_mode"] = args.mode

    pack = {
        "title": title,
        "scene_count": len(prompts),
        "google_flow_policy": sdata.get("google_flow_policy", {}),
        "step_1_preflight": {"tool": "deepx_check_login", "args": {}},
        "step_2_character_pipeline": {
            "tool": "deepx_auto_character_pipeline",
            "args": {
                "aspect_ratio": ratio,
                "characters": chars,
                "video_model": _map_pipeline_video_model(gen_video_model),
                "wait_for_completion": True,
            },
        },
        "step_3_generate": {"tool": "deepx_generate", "args": gen_payload},
        "step_4_agent_batches": [
            {
                "part": idx + 1,
                "count": len(chunk),
                "tool": "deepx_flow_agent_batch_queue",
                "args": {
                    "media_type": "video",
                    "aspect_ratio": ratio,
                    "quality": args.quality,
                    "video_model": gen_video_model,
                    "image_model": args.image_model,
                    "max_per_batch": 24,
                    "autopilot": True,
                    "total_count": len(chunk),
                    "prompt_or_storyboard": "\n\n".join(chunk),
                },
            }
            for idx, chunk in enumerate(batches)
        ],
    }

    pack_p = proj / "DEEPX_FLOW_PACK.json"
    pack_p.write_text(json.dumps(pack, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    build_dir = proj / "build"
    build_dir.mkdir(parents=True, exist_ok=True)
    sb_p = build_dir / "deepx_storyboard.txt"
    sb_p.write_text("\n\n".join(prompts) + "\n", encoding="utf-8")
    print(f"Wrote DeepX pack ({len(prompts)} scenes, {len(batches)} <=24 batch part(s), {len(char_names)} @handles, dur={avg_dur}s) -> {pack_p}")
    print(f"Wrote plain storyboard -> {sb_p}")


def _target_dims(ratio: str, res: int) -> tuple:
    base = res or 720
    if ratio == "16:9":
        w, h = int(round(base * 16 / 9)), base
    elif ratio == "1:1":
        w, h = base, base
    else:
        w, h = base, int(round(base * 16 / 9))
    return (w + (w % 2), h + (h % 2))


def _ass_time(sec: float) -> str:
    sec = max(0.0, float(sec))
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def _contains_non_latin(text: str) -> bool:
    for ch in str(text or ""):
        if "\u0900" <= ch <= "\u097f":
            return True
        cat = unicodedata.category(ch)
        if cat.startswith(("L", "M")) and "LATIN" not in unicodedata.name(ch, ""):
            return True
    return False


def _ff_filter_escape(val: str) -> str:
    s = str(val).replace("\\", "/")
    for ch in ("\\", ":", "'"):
        s = s.replace(ch, "\\" + ch)
    for ch in ("\\", ":", "'", ",", ";", "[", "]", " "):
        s = s.replace(ch, "\\" + ch)
    return s


def _build_flow_ass_captions(proj: Path, w: int, h: int, out_ass: Path) -> bool:
    """Create crisp word-pop ASS subtitles from build/timing.json or LINES.tsv."""
    tim_p = proj / "build" / "timing.json"
    lines_p = proj / "LINES.tsv"
    cues = []
    if tim_p.exists():
        try:
            td = json.loads(tim_p.read_text(encoding="utf-8"))
            if isinstance(td.get("words"), list) and td["words"]:
                for idx, wd in enumerate(td["words"]):
                    txt = _clean_caption_text(wd.get("w", ""))
                    if not txt:
                        continue
                    s0 = float(wd["start"])
                    s1 = float(wd["end"])
                    if idx + 1 < len(td["words"]):
                        s1 = min(float(td["words"][idx + 1]["start"]), max(s1 + 0.06, s0 + 0.14))
                    cues.append((s0, max(s0 + 0.08, s1), txt.upper(), False))
            elif isinstance(td.get("lines"), list):
                for ln in td["lines"]:
                    txt = _clean_caption_text(ln.get("text", ""))
                    if txt:
                        cues.append((float(ln["start"]), float(ln["end"]), txt.replace("*", ""), "*" in txt))
        except Exception:
            cues = []
    if not cues and lines_p.exists():
        rows = _read_tsv_rows(lines_p)
        for row in rows:
            words = row["text"].split()
            if not words:
                continue
            dt = (row["end_s"] - row["start_s"]) / len(words)
            for k, raw in enumerate(words):
                hl = "*" in raw
                clean_w = raw.replace("*", "").strip()
                if not clean_w:
                    continue
                s0 = row["start_s"] + k * dt
                s1 = s0 + dt
                cues.append((s0, s1, clean_w.upper() if hl else clean_w, hl))
    if not cues:
        return False

    has_non_latin = any(_contains_non_latin(txt) for _, _, txt, _ in cues)
    font_name = "Arial" if has_non_latin else "Inter Display"
    fs = max(36, int(round(min(w, h) * 0.075)))
    mv = int(round(h * (0.12 if w > h else 0.24)))
    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {w}\n"
        f"PlayResY: {h}\n"
        "WrapStyle: 2\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Default,{font_name},{fs},&H00FFFFFF,&H001FDFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,40,40,{mv},1\n"
        f"Style: Highlight,{font_name},{int(fs*1.08)},&H001FDCFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,105,105,0,0,1,7,3,2,40,40,{mv},1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    events_lines = []
    for s0, s1, txt, hl in cues:
        safe = txt.replace("{", "(").replace("}", ")")
        st = "Highlight" if hl else "Default"
        pop = r"{\fscx86\fscy86\t(0,70,\fscx104\fscy104)\t(70,130,\fscx100\fscy100)}"
        events_lines.append(f"Dialogue: 0,{_ass_time(s0)},{_ass_time(s1)},{st},,0,0,0,,{pop}{safe}")
    out_ass.write_text(header + "\n".join(events_lines) + "\n", encoding="utf-8")
    return True


def cmd_assemble_flow(args):
    proj = Path(args.project).resolve()
    shots_p = proj / "SHOTS.json"
    sdata = json.loads(shots_p.read_text(encoding="utf-8")) if shots_p.exists() else {}
    shots = sdata.get("shots", [])
    title = sdata.get("title", proj.name)
    slug = _slug(title)
    ratio = args.ratio or sdata.get("ratio", "9:16")
    w, h = _target_dims(ratio, args.res)

    if args.clips_dir:
        cdir = Path(args.clips_dir).expanduser().resolve()
    else:
        candidates = [proj / "clips", Path.home() / "deepx_renders" / slug, Path.home() / "flow-media"]
        cdir = next((p for p in candidates if p.is_dir()), proj / "clips")
    if not cdir.is_dir():
        sys.exit(f"Clips directory not found: {cdir}")

    clips = sorted(
        [p for p in cdir.iterdir() if p.is_file() and p.suffix.lower() in (".mp4", ".mov", ".webm", ".mkv")],
        key=_natural_key,
    )
    if not clips:
        sys.exit(f"No video clips (.mp4/.mov/.webm/.mkv) found in {cdir}")

    if shots_p.exists() and len(clips) != len(shots):
        print(f"[WARN] Clip count ({len(clips)}) differs from SHOTS.json scenes ({len(shots)})")

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        sys.exit("ffmpeg not found on PATH")

    low_ram = _is_low_ram(args.lowram)
    tmp_dir = proj / "build" / "flow_tmp"
    shutil.rmtree(tmp_dir, ignore_errors=True)
    tmp_dir.mkdir(parents=True, exist_ok=True)
    out_p = Path(args.out).resolve() if args.out else (proj / "out" / f"{slug}_flow.mp4")
    out_p.parent.mkdir(parents=True, exist_ok=True)
    mix_wav = proj / "build" / "mix.wav"
    audio = mix_wav.exists() and not args.no_audio

    ass_p = tmp_dir / "flow_captions.ass"
    burn_subs = (not args.no_captions) and _build_flow_ass_captions(proj, w, h, ass_p)

    try:
        norm_files = []
        vf = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,format=yuv420p"
        for idx, clip in enumerate(clips):
            out_chunk = tmp_dir / f"c_{idx:04d}.mp4"
            dur_cap = float(shots[idx]["duration_s"]) if idx < len(shots) and shots[idx].get("duration_s") else None
            cmd = [ffmpeg, "-v", "error", "-y", "-i", str(clip)]
            if dur_cap:
                cmd += ["-t", f"{dur_cap:.2f}"]
            cmd += [
                "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", str(args.crf),
                "-video_track_timescale", "90000", "-g", "30",
            ]
            if low_ram:
                cmd += ["-threads", "2", "-rc-lookahead", "10"]
            cmd.append(str(out_chunk))
            subprocess.run(cmd, check=True)
            norm_files.append(out_chunk)

        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text("\n".join(f"file '{p.name}'" for p in norm_files), encoding="utf-8")
        jcmd = [ffmpeg, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt)]
        if audio:
            jcmd += ["-i", str(mix_wav)]
        if burn_subs:
            ass_text = ass_p.read_text(encoding="utf-8")
            has_non_latin = _contains_non_latin(ass_text)
            fonts_dir = ROOT / "engine" / "fonts"
            if not has_non_latin and fonts_dir.is_dir():
                ass_vf = f"ass=flow_captions.ass:fontsdir={_ff_filter_escape(str(fonts_dir.resolve()))}"
            else:
                ass_vf = "ass=flow_captions.ass"
            jcmd += ["-vf", ass_vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", str(args.crf), "-pix_fmt", "yuv420p"]
            if low_ram:
                jcmd += ["-threads", "2", "-rc-lookahead", "10"]
        else:
            jcmd += ["-c:v", "copy"]
        jcmd += ["-movflags", "+faststart"]
        if audio:
            jcmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
        jcmd.append(str(out_p))
        subprocess.run(jcmd, cwd=str(tmp_dir), check=True)

        flow_dur = 0.0
        ffprobe = shutil.which("ffprobe")
        if ffprobe and out_p.exists():
            pr = subprocess.run(
                [ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "json", str(out_p)],
                capture_output=True, text=True,
            )
            if pr.returncode == 0:
                try:
                    flow_dur = float((json.loads(pr.stdout).get("format") or {}).get("duration") or 0.0)
                except Exception:
                    flow_dur = 0.0
        if flow_dur <= 0.0 and shots:
            flow_dur = sum(float(shots[i].get("duration_s") or 0.0) for i in range(min(len(clips), len(shots))))
        flow_info = {
            "duration": round(flow_dur, 3),
            "fps": 30,
            "width": w,
            "height": h,
            "clips": len(norm_files),
        }
        (proj / "build").mkdir(parents=True, exist_ok=True)
        (proj / "build" / "flow_info.json").write_text(json.dumps(flow_info, indent=2) + "\n", encoding="utf-8")
        print(f"flow video: {out_p} ({len(norm_files)} clip(s), {w}x{h} @ 30fps, captions: {'yes' if burn_subs else 'no'}, audio: {'yes' if audio else 'no'})")
    finally:
        if not args.keep_temp:
            shutil.rmtree(tmp_dir, ignore_errors=True)


def _parse_time_span(t_str: str):
    m = re.findall(r"(\d+(?:\.\d+)?)", str(t_str or ""))
    if len(m) >= 2:
        return float(m[1]) - float(m[0])
    return None


def cmd_validate(args):
    proj = Path(args.project).resolve()
    cat = _extract_engine_catalog()
    errors = []
    warnings = []
    valid_shots_sizes = {"extreme", "close", "medium", "cowboy", "full", "wide", "establishing"}
    valid_angles = {"eye", "low", "high", "top", "worm"}
    valid_froms = {"front", "front-left", "front-right", "left", "right", "behind", "back", "behind-left", "behind-right"}
    valid_beats = {"establish", "rule", "reveal", "realize", "fear", "tension", "search", "chase", "awe", "crowd", "calm", "sfx", "overhead", "punchline"}

    story_p = proj / "story.json"
    if story_p.exists():
        try:
            data = json.loads(story_p.read_text(encoding="utf-8"))
            shots = data.get("shots", [])
            if not shots:
                errors.append("story.json has 0 shots")
            style_obj = data.get("style")
            if isinstance(style_obj, dict) and isinstance(style_obj.get("caption"), dict):
                cap = style_obj["caption"]
                cdes = cap.get("design")
                if cdes is not None and cdes not in {"classic", "glow", "kinetic", "pop3d", "pill", "box"}:
                    errors.append(f"story.style.caption.design invalid '{cdes}' (valid: classic, glow, kinetic, pop3d, pill, box)")
                canim = cap.get("anim")
                if canim is not None and canim not in {"pop", "bounce", "rise", "none"}:
                    errors.append(f"story.style.caption.anim invalid '{canim}' (valid: pop, bounce, rise, none)")
            for cid, cspec in (data.get("cast") or {}).items():
                if isinstance(cspec, dict):
                    if cspec.get("preset") and cspec["preset"] not in cat["presets"]:
                        warnings.append(f"story.cast.{cid} unknown preset '{cspec['preset']}'")
                    if cspec.get("expr") and cspec["expr"] not in cat["expressions"]:
                        errors.append(f"story.cast.{cid} unknown expr '{cspec['expr']}' (valid: {', '.join(sorted(cat['expressions']))})")

            for i, sh in enumerate(shots):
                sname = sh.get("set", "studio")
                if sname not in cat["sets"]:
                    errors.append(f"shot[{i}] unknown set '{sname}'")
                mood = sh.get("mood")
                if mood and mood not in ("day", "sunset", "night"):
                    errors.append(f"shot[{i}] invalid mood '{mood}' (use day, sunset, night)")
                if sh.get("beat") and sh["beat"] not in valid_beats:
                    warnings.append(f"shot[{i}] unknown beat '{sh['beat']}'")
                for tr_key in ("in", "out"):
                    tv = sh.get(tr_key)
                    tname = tv.get("type") if isinstance(tv, dict) else tv
                    if isinstance(tname, str) and tname not in cat["transitions"]:
                        warnings.append(f"shot[{i}] unknown {tr_key} transition '{tname}'")
                for ln in sh.get("lines", []):
                    ltxt = ln if isinstance(ln, str) else (ln.get("text") or "")
                    if re.search(r"<[^>]+>|\[[^\]]*\]", ltxt):
                        errors.append(f"shot[{i}] line contains leaked TTS markup tag: {ltxt!r}")
                for aid, aspec in (sh.get("cast") or {}).items():
                    if not isinstance(aspec, dict):
                        continue
                    sp = aspec.get("spot")
                    if isinstance(sp, str) and sname in cat["sets"] and cat["sets"][sname] and sp not in cat["sets"][sname]:
                        warnings.append(f"shot[{i}].cast.{aid} spot '{sp}' not in set '{sname}'")
                    if aspec.get("expr") and aspec["expr"] not in cat["expressions"]:
                        errors.append(f"shot[{i}].cast.{aid} unknown expr '{aspec['expr']}'")
                    hold_v = aspec.get("hold")
                    if hold_v is not None:
                        hname = hold_v.get("type") if isinstance(hold_v, dict) else hold_v
                        if isinstance(hname, str):
                            if hname not in cat["props"]:
                                errors.append(f"shot[{i}].cast.{aid} unknown held prop '{hname}'")
                        else:
                            errors.append(f"shot[{i}].cast.{aid} invalid hold prop {hold_v!r}")
                    for act in aspec.get("do", []):
                        aname = act.get("do") or act.get("a") or act.get("action")
                        if aname and aname not in cat["actions"]:
                            errors.append(f"shot[{i}].cast.{aid} unknown action '{aname}'")
                        if act.get("expr") and act["expr"] not in cat["expressions"]:
                            errors.append(f"shot[{i}].cast.{aid} unknown do.expr '{act['expr']}'")
                for pr in sh.get("props", []):
                    if pr.get("type") and pr["type"] not in cat["props"]:
                        errors.append(f"shot[{i}] unknown prop '{pr['type']}'")
                cam = sh.get("camera") or {}
                if cam.get("shot") and cam["shot"] not in valid_shots_sizes:
                    errors.append(f"shot[{i}] unknown camera.shot '{cam['shot']}'")
                if cam.get("angle") and cam["angle"] not in valid_angles:
                    errors.append(f"shot[{i}] unknown camera.angle '{cam['angle']}'")
                if isinstance(cam.get("from"), str) and cam["from"] not in valid_froms:
                    warnings.append(f"shot[{i}] unknown camera.from '{cam['from']}'")
                mv = cam.get("move")
                if mv:
                    mv_list = mv if isinstance(mv, list) else [mv]
                    for m_item in mv_list:
                        m_name = m_item.get("move") if isinstance(m_item, dict) else m_item
                        if isinstance(m_name, str) and m_name not in cat["moves"] and m_name not in cat["recipes"]:
                            errors.append(f"shot[{i}] unknown camera move/recipe '{m_name}'")
                shot_cast = set((sh.get("cast") or {}).keys())
                for fx in sh.get("fx", []):
                    sfx_v = fx.get("sfx")
                    if isinstance(sfx_v, str) and sfx_v not in cat["sfx"]:
                        warnings.append(f"shot[{i}] references unknown SFX '{sfx_v}'")
                    ic = fx.get("icon")
                    if isinstance(ic, str) and ic not in cat["icons"] and len(ic) > 2:
                        warnings.append(f"shot[{i}] icon '{ic}' not a vector icon; relies on emoji font")
                    for fx_key in ("bulb", "sparkle", "glint", "shockwave", "on"):
                        if fx_key in fx:
                            fv = fx[fx_key]
                            target = fv.get("on") if (fx_key == "shockwave" and isinstance(fv, dict)) else fv
                            if isinstance(target, str) and target != "crowd" and target not in shot_cast:
                                warnings.append(f"shot[{i}] fx.{fx_key} target '{target}' not in shot.cast")
            print(f"[ OK ] story.json checked ({len(shots)} shots, title='{data.get('title', '')}')")
        except Exception as exc:
            errors.append(f"story.json parse error: {exc}")
    else:
        warnings.append("story.json not present (ok if using Cloud AI Video mode only)")

    shots_p = proj / "SHOTS.json"
    if shots_p.exists():
        try:
            sdata = json.loads(shots_p.read_text(encoding="utf-8"))
            has_bible = (proj / "CHARACTER_BIBLE.md").exists()
            missing_handle = 0
            for i, sh in enumerate(sdata.get("shots", [])):
                pr = (sh.get("prompt") or "").lower()
                if "zero text" not in pr:
                    warnings.append(f"SHOTS.json scene {i+1} missing 'zero text' style lock")
                if has_bible and "@" not in (sh.get("prompt") or "") and not sh.get("character_handles"):
                    missing_handle += 1
                vm = sh.get("video_model", "")
                if vm in ("Omni 1.1 Flash", "Veo 3.1 - Quality", "Veo 3.1 - Fast"):
                    warnings.append(f"SHOTS.json scene {i+1} uses legacy model '{vm}' retiring Dec 5, 2026 — prefer 'Omni Flash 1.2' or 'Veo 3.1 - Lite'")
                dur = sh.get("duration_s")
                if dur is None:
                    dur = _parse_time_span(sh.get("time", ""))
                if dur is not None:
                    d_val = float(dur)
                    if d_val > 6.5:
                        errors.append(
                            f"SHOTS.json scene {i+1} is {d_val:.1f}s (> 6s Google Flow limit) — split into 4s-6s scenes via `lines-to-shots`"
                        )
                    elif d_val < 3.0:
                        warnings.append(f"SHOTS.json scene {i+1} is short ({d_val:.1f}s); recommend 4s-6s per Google Flow clip")
                    elif "veo" in vm.lower() and int(round(d_val)) not in (4, 6, 8):
                        errors.append(f"SHOTS.json scene {i+1} duration {d_val:.1f}s invalid for Veo (must be 4, 6, or 8s)")
            if missing_handle:
                warnings.append(f"{missing_handle} SHOTS.json scene(s) have no DeepX @handle reference lock")
            print(f"[ OK ] SHOTS.json checked ({len(sdata.get('shots', []))} scenes)")
        except Exception as exc:
            errors.append(f"SHOTS.json parse error: {exc}")

    edit_p = proj / "EDIT.json"
    if edit_p.exists():
        try:
            ed = json.loads(edit_p.read_text(encoding="utf-8"))
            emgs = ed.get("engagement_motion_graphics", [])
            prev_d = None
            for idx, item in enumerate(emgs):
                d = item.get("design")
                if d and d == prev_d:
                    warnings.append(f"EDIT.json item[{idx}] repeats design '{d}' back-to-back")
                prev_d = d
            print(f"[ OK ] EDIT.json checked ({len(emgs)} motion-graphic cue(s))")
        except Exception as exc:
            errors.append(f"EDIT.json parse error: {exc}")

    pack_p = proj / "DEEPX_FLOW_PACK.json"
    if pack_p.exists():
        try:
            pk = json.loads(pack_p.read_text(encoding="utf-8"))
            s2 = (pk.get("step_2_character_pipeline") or {}).get("args") or {}
            if s2.get("video_model") and s2["video_model"] not in ("veo-quality", "veo-lite", "veo-omni"):
                errors.append(f"DEEPX_FLOW_PACK.json step_2 invalid video_model '{s2['video_model']}' (must be veo-omni|veo-lite|veo-quality)")
            s3 = (pk.get("step_3_generate") or {}).get("args") or {}
            if (s3.get("max_per_part") or 0) > 24:
                errors.append("DEEPX_FLOW_PACK.json step_3 max_per_part > 24")
            for b in pk.get("step_4_agent_batches", []):
                b_args = b.get("args") or {}
                part_lbl = b.get("part")
                for bad_k in ("prompts", "duration", "character_names", "download"):
                    if bad_k in b_args or bad_k in b:
                        errors.append(f"DEEPX_FLOW_PACK.json batch {part_lbl} contains invalid legacy key '{bad_k}'")
                pos_sb = b_args.get("prompt_or_storyboard")
                if not isinstance(pos_sb, str) or not pos_sb.strip():
                    errors.append(f"DEEPX_FLOW_PACK.json batch {part_lbl} missing non-empty 'prompt_or_storyboard'")
                mpb = b_args.get("max_per_batch")
                if not isinstance(mpb, (int, float)) or isinstance(mpb, bool) or mpb <= 0 or mpb > 24:
                    errors.append(f"DEEPX_FLOW_PACK.json batch {part_lbl} invalid max_per_batch ({mpb!r}; must be 1..24)")
                tc = b_args.get("total_count")
                if not isinstance(tc, (int, float)) or isinstance(tc, bool) or tc <= 0 or tc > 24:
                    errors.append(f"DEEPX_FLOW_PACK.json batch {part_lbl} invalid total_count ({tc!r}; must be 1..24)")
                if (b.get("count") or 0) > 24:
                    errors.append(f"DEEPX_FLOW_PACK.json batch {part_lbl} exceeds 24-item Agent limit")
            print(f"[ OK ] DEEPX_FLOW_PACK.json checked ({pk.get('scene_count', 0)} scenes)")
        except Exception as exc:
            errors.append(f"DEEPX_FLOW_PACK.json parse error: {exc}")

    lines_p = proj / "LINES.tsv"
    if lines_p.exists():
        with lines_p.open("r", encoding="utf-8") as f:
            prev_end = -1.0
            n_lines = 0
            for idx, r in enumerate(csv.DictReader(f, delimiter="\t")):
                raw_txt = (r.get("spoken_text") or "").strip()
                if not raw_txt:
                    continue
                n_lines += 1
                if re.search(r"<[^>]+>|\[[^\]]*\]", raw_txt):
                    errors.append(f"LINES.tsv row {idx+1} contains raw TTS markup tag: {raw_txt!r}")
                try:
                    s0, s1 = float(r["start_s"]), float(r["end_s"])
                    if s1 <= s0 or s0 < prev_end - 0.05:
                        warnings.append(f"LINES.tsv row {idx+1} non-monotonic timing ({s0}..{s1})")
                    prev_end = s1
                except Exception:
                    pass
        print(f"[ OK ] LINES.tsv checked ({n_lines} lines)")

    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")
    sys.exit(1 if errors else 0)


def cmd_verify(args):
    proj = Path(args.project).resolve()
    ffprobe = shutil.which("ffprobe")
    ffmpeg = shutil.which("ffmpeg")
    if not ffprobe or not ffmpeg:
        sys.exit("Both ffprobe and ffmpeg are required for `verify`.")

    if args.video:
        vid = Path(args.video).resolve()
    else:
        mp4s = sorted((proj / "out").glob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
        if not mp4s:
            sys.exit(f"No MP4 found in {proj / 'out'} — pass --video <path>")
        vid = mp4s[0]
    if not vid.exists():
        sys.exit(f"Video file not found: {vid}")

    pr = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate", "-of", "json", str(vid)],
        capture_output=True, text=True, check=True,
    )
    info = json.loads(pr.stdout)
    streams = info.get("streams", [])
    v_streams = [s for s in streams if s.get("codec_type") == "video"]
    a_streams = [s for s in streams if s.get("codec_type") == "audio"]
    dur = float((info.get("format") or {}).get("duration") or 0)
    size_mb = int((info.get("format") or {}).get("size") or 0) / 1048576

    errors, warnings = [], []
    if not v_streams:
        errors.append("Missing video stream")
    if dur <= 0.2:
        errors.append(f"Invalid short duration: {dur:.2f}s")
    if not a_streams and not args.no_audio:
        errors.append("Missing audio stream (pass --no-audio if silent render intended)")

    # Check expected duration from build/flow_info.json, build/render.json, or build/info.json
    meta_order = ("flow_info.json", "render.json", "info.json") if vid.name.endswith("_flow.mp4") else ("render.json", "info.json", "flow_info.json")
    for jname in meta_order:
        jp = proj / "build" / jname
        if jp.exists():
            exp_dur = float(json.loads(jp.read_text(encoding="utf-8")).get("duration") or 0)
            if exp_dur > 0 and abs(dur - exp_dur) > 0.75:
                warnings.append(f"Video duration {dur:.2f}s differs from {jname} ({exp_dur:.2f}s)")
            break

    # Check audio at start (0..1s), end (last 1.2s), and integrated loudness (-14 LUFS)
    if a_streams:
        def _mean_db(ss: float, d: float):
            r = subprocess.run(
                [ffmpeg, "-v", "info", "-ss", f"{max(0.0, ss):.2f}", "-t", f"{d:.2f}", "-i", str(vid), "-af", "volumedetect", "-f", "null", "-"],
                capture_output=True, text=True,
            )
            m = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", r.stderr)
            return float(m.group(1)) if m else -91.0

        start_db = _mean_db(0.0, min(1.0, dur))
        end_db = _mean_db(max(0.0, dur - 1.2), min(1.2, dur))
        if start_db < -65.0:
            warnings.append(f"Opening 1s audio is very quiet ({start_db:.1f} dB)")
        if end_db < -65.0:
            warnings.append(f"Final 1.2s audio is very quiet ({end_db:.1f} dB)")

        ln = subprocess.run(
            [ffmpeg, "-v", "info", "-i", str(vid), "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
            capture_output=True, text=True,
        )
        jm = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", ln.stderr, re.S)
        lufs_str = ""
        if jm:
            ld = json.loads(jm.group(0))
            in_i = float(ld.get("input_i", -99))
            in_tp = float(ld.get("input_tp", -99))
            lufs_str = f" | loudness={in_i:.1f} LUFS, true_peak={in_tp:.1f} dBTP"
            if in_tp > -0.2:
                warnings.append(f"True peak {in_tp:.1f} dBTP near clipping (> -0.2 dBTP)")
            if in_i > -8.0 or in_i < -26.0:
                warnings.append(f"Integrated loudness {in_i:.1f} LUFS far from -14 LUFS target")
    else:
        start_db, end_db, lufs_str = None, None, ""

    # Extract 6-frame verification strip
    strip_p = proj / "build" / "verify_frames.jpg"
    strip_p.parent.mkdir(parents=True, exist_ok=True)
    fps_sample = max(0.2, 6.0 / max(1.0, dur))
    subprocess.run(
        [ffmpeg, "-v", "error", "-y", "-i", str(vid), "-vf", f"fps={fps_sample:.4f},scale=240:-1,tile=6x1", "-frames:v", "1", str(strip_p)],
        check=False,
    )

    vs = v_streams[0] if v_streams else {}
    print(f"=== Verify: {vid.name} ({size_mb:.2f} MB, {dur:.2f}s) ===")
    print(f"  Video: {vs.get('codec_name')} {vs.get('width')}x{vs.get('height')} @ {vs.get('r_frame_rate')}")
    if a_streams:
        print(f"  Audio: {a_streams[0].get('codec_name')} | start_mean={start_db:.1f} dB | end_mean={end_db:.1f} dB{lufs_str}")
    if strip_p.exists():
        print(f"  Frames strip: {strip_p}")
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [FAIL] {e}")
    sys.exit(1 if errors else 0)


def main():
    p = argparse.ArgumentParser(description="Roblox Viral Video Studio — Universal Engine CLI (v2.3.0)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("doctor", help="Check environment, 3D engine & SFX assets")
    sub.add_parser("catalog", help="List available 3D assets, SFX, TTS engines & examples")

    p_init = sub.add_parser("init", help="Initialize a universal project workspace")
    p_init.add_argument("project", help="Target project folder")
    p_init.add_argument("--title", default="", help="Project title")
    p_init.add_argument("--ratio", default="9:16", choices=["9:16", "16:9", "1:1"])
    p_init.add_argument("--lang", default="en", help="Script language (en, hinglish, hi, ne, es)")
    p_init.add_argument("--mode", default="hybrid", choices=["3d", "ai-video", "hybrid"])

    p_conv = sub.add_parser("lines-to-story", help="Convert LINES.tsv to 3D story.json with extraordinary motion graphics")
    p_conv.add_argument("lines", help="Path to LINES.tsv")
    p_conv.add_argument("output", help="Output story.json path")
    p_conv.add_argument("--title", default="Blocky Viral Short")
    p_conv.add_argument("--set", dest="set_name", default="city", help="Default 3D set (city, plaza, court, classroom, bedroom)")
    p_conv.add_argument("--ratio", default="9:16", choices=["9:16", "16:9", "1:1"])

    p_shots = sub.add_parser("lines-to-shots", help="Split LINES.tsv into 4s-6s Google Flow scenes (no 15s monoliths)")
    p_shots.add_argument("lines", help="Path to LINES.tsv")
    p_shots.add_argument("output", help="Output SHOTS.json path")
    p_shots.add_argument("--title", default="Blocky Viral Short")
    p_shots.add_argument("--ratio", default="9:16", choices=["9:16", "16:9", "1:1"])
    p_shots.add_argument("--lang", default="en")
    p_shots.add_argument("--min-sec", type=float, default=4.0)
    p_shots.add_argument("--target-sec", type=float, default=5.0)
    p_shots.add_argument("--max-sec", type=float, default=6.0)
    p_shots.add_argument("--video-model", default="Omni Flash 1.2")

    p_dx = sub.add_parser("deepx-pack", help="Export ready-to-run DeepX MCP payloads (DEEPX_FLOW_PACK.json)")
    p_dx.add_argument("project", help="Project directory")
    p_dx.add_argument("--mode", default="", choices=["", "agent", "standard"], help="Optional DeepX generation_mode")
    p_dx.add_argument("--video-model", default="Omni Flash 1.2")
    p_dx.add_argument("--image-model", default="Nano Banana 2.1")
    p_dx.add_argument("--quality", default="1080p", choices=["720p", "1080p", "2k", "4k"])

    p_asm = sub.add_parser("assemble-flow", help="Trim, normalize, caption & stitch downloaded Google Flow clips + mix.wav -> MP4")
    p_asm.add_argument("project", help="Project directory")
    p_asm.add_argument("--clips-dir", default="", help="Folder containing downloaded Flow .mp4 clips")
    p_asm.add_argument("--out", default="", help="Output MP4 path (default out/<title>_flow.mp4)")
    p_asm.add_argument("--ratio", default="", choices=["", "9:16", "16:9", "1:1"])
    p_asm.add_argument("--res", type=int, default=720, help="Target short edge px (720 or 1080)")
    p_asm.add_argument("--crf", type=int, default=18)
    p_asm.add_argument("--no-audio", action="store_true")
    p_asm.add_argument("--no-captions", action="store_true")
    p_asm.add_argument("--lowram", action="store_true")
    p_asm.add_argument("--keep-temp", action="store_true")

    p_tts = sub.add_parser("tts-format", help="Format script/LINES.tsv for TTS engines")
    p_tts.add_argument("input", help="Path to .txt or LINES.tsv")
    p_tts.add_argument("--engine", default="all", choices=["gemini", "elevenlabs", "cartesia", "sarvam", "edge", "clean", "all"])
    p_tts.add_argument("--out", default="", help="Optional output file path")

    p_val = sub.add_parser("validate", help="Strict audit of story.json, LINES.tsv, EDIT.json, SHOTS.json & DEEPX_FLOW_PACK.json")
    p_val.add_argument("project", help="Project directory")

    p_ver = sub.add_parser("verify", help="Post-render ffprobe + start/end audio + -14 LUFS QA gate")
    p_ver.add_argument("project", help="Project directory")
    p_ver.add_argument("--video", default="", help="Optional explicit MP4 path")
    p_ver.add_argument("--no-audio", action="store_true")

    args = p.parse_args()
    dispatch = {
        "doctor": cmd_doctor,
        "catalog": cmd_catalog,
        "init": cmd_init,
        "lines-to-story": cmd_lines_to_story,
        "lines-to-shots": cmd_lines_to_shots,
        "deepx-pack": cmd_deepx_pack,
        "assemble-flow": cmd_assemble_flow,
        "tts-format": cmd_tts_format,
        "validate": cmd_validate,
        "verify": cmd_verify,
    }
    dispatch[args.cmd](args)


if __name__ == "__main__":
    main()
