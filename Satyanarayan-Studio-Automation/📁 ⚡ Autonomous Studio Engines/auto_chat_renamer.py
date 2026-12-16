#!/usr/bin/env python3
"""Autonomous Chat Renaming Engine for AntiGem & Satyanarayan Mobile Studio.

Inspects all conversations in ~/.gemini/antigravity-cli/.
If a chat has a generic, default, or empty title (e.g. 'Instagram Reel Analysis',
'New Conversation', 'Download Instagram Reel Video', 'Plugin', etc.), it analyzes the
transcript, extracts the specific subject, creator, reel ID, or tool, and assigns a
crystal-clear descriptive title. Updates annotations, conversation_summaries.db,
and agyhub_summaries_proto.pb.
"""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

HOME = Path.home()
GEMINI_CLI_DIR = HOME / ".gemini" / "antigravity-cli"
BRAIN_DIR = GEMINI_CLI_DIR / "brain"
ANN_DIR = GEMINI_CLI_DIR / "annotations"
DB_PATH = GEMINI_CLI_DIR / "conversation_summaries.db"
PB_PATH = GEMINI_CLI_DIR / "agyhub_summaries_proto.pb"

GENERIC_PATTERNS = [
    re.compile(r"^instagram\s+reel\s+(analysis|download|summary|request|content)", re.I),
    re.compile(r"^download\s+instagram\s+reel", re.I),
    re.compile(r"^automatic\s+video\s+edit", re.I),
    re.compile(r"^new\s+conversation", re.I),
    re.compile(r"^general\s+greeting", re.I),
    re.compile(r"^create\s+youtube\s+video$", re.I),
    re.compile(r"^(plugin|notion|canva|udhyog\s+aadhar)$", re.I),
    re.compile(r"^untitled", re.I),
    re.compile(r"^$", re.I),
]


def is_generic_title(title: str) -> bool:
    t = (title or "").strip()
    if not t or len(t) < 3:
        return True
    return any(p.search(t) for p in GENERIC_PATTERNS)


def encode_varint(n: int) -> bytes:
    res = bytearray()
    while n > 0x7F:
        res.append((n & 0x7F) | 0x80)
        n >>= 7
    res.append(n)
    return bytes(res)


def decode_varint(b: bytes | bytearray, pos: int) -> tuple[int, int]:
    res = 0
    shift = 0
    while True:
        byte = b[pos]
        res |= (byte & 0x7F) << shift
        pos += 1
        if not (byte & 0x80):
            break
        shift += 7
    return res, pos


def update_raw_summary_bytes(raw: bytes | None, new_title: str) -> bytes:
    t_bytes = new_title.encode("utf-8")
    if not raw or raw[0] != 0x0A:
        return b"\x0a" + encode_varint(len(t_bytes)) + t_bytes + (raw or b"")
    old_len, pos = decode_varint(raw, 1)
    rest = raw[pos + old_len :]
    return b"\x0a" + encode_varint(len(t_bytes)) + t_bytes + rest


def extract_chat_intel(cid: str) -> dict:
    tpath = BRAIN_DIR / cid / ".system_generated" / "logs" / "transcript.jsonl"
    intel = {"user_prompts": [], "assistant_text": "", "urls": [], "creator": "", "shortcode": "", "headings": []}
    if not tpath.exists():
        return intel

    try:
        with open(tpath, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                try:
                    obj = json.loads(line)
                    typ = obj.get("type")
                    content = obj.get("content", "")
                    if typ == "USER_INPUT" and content:
                        cleaned = re.sub(r"<antigem-expansion.*?</antigem-expansion>", "", content, flags=re.DOTALL)
                        cleaned = re.sub(r"<ADDITIONAL_METADATA>.*?</ADDITIONAL_METADATA>", "", cleaned, flags=re.DOTALL)
                        cleaned = re.sub(r"<USER_SETTINGS_CHANGE>.*?</USER_SETTINGS_CHANGE>", "", cleaned, flags=re.DOTALL)
                        cleaned = cleaned.replace("<USER_REQUEST>", "").replace("</USER_REQUEST>", "").strip()
                        if cleaned and cleaned not in intel["user_prompts"]:
                            intel["user_prompts"].append(cleaned)

                        # URL extraction
                        urls = re.findall(r"https?://[^\s<>\"']+", content)
                        for u in urls:
                            if u not in intel["urls"]:
                                intel["urls"].append(u)

                    elif typ == "PLANNER_RESPONSE" and content:
                        if not intel["assistant_text"]:
                            intel["assistant_text"] = content[:1500]
                        heads = re.findall(r"#+\s*([^\n\r]+)", content)
                        for h in heads:
                            h_clean = re.sub(r"[*_`]", "", h).strip()
                            if h_clean and h_clean not in intel["headings"]:
                                intel["headings"].append(h_clean)
                except Exception:
                    pass
    except Exception:
        pass

    # Extract Instagram Reel shortcode
    for u in intel["urls"]:
        m = re.search(r"instagram\.com/reel/([^/?&]+)", u)
        if m:
            intel["shortcode"] = m.group(1)
            break

    # Extract creator handle
    all_text = (intel["assistant_text"] + " " + " ".join(intel["user_prompts"]))
    m_creator = re.search(r"@([a-zA-Z0-9_.]+)", all_text)
    if m_creator:
        handle = m_creator.group(1).rstrip(".")
        if handle.lower() not in ("gmail", "here", "http", "https"):
            intel["creator"] = handle

    return intel


def generate_descriptive_title(cid: str, current_title: str) -> str:
    intel = extract_chat_intel(cid)
    prompts = intel["user_prompts"]
    full_prompt = " ".join(prompts)
    first_prompt = prompts[0] if prompts else ""
    asst = intel["assistant_text"]

    # 1. Instagram Reel
    if intel["shortcode"] or "instagram.com/reel/" in full_prompt:
        code = intel["shortcode"][:11] if intel["shortcode"] else ""
        creator = f"@{intel['creator']}" if intel["creator"] else ""

        # Check for prominent topics in assistant text
        topic = ""
        # Match common patterns in response
        m_topic = re.search(r'(?:विषय|subject|topic|title)\s*[:*"\s]+(?:“|")?([^"\n\r*”]+)', asst, re.I)
        if m_topic:
            topic = m_topic.group(1).strip()
            topic = re.sub(r"^(Instagram Reel|Reel|Video)\s*[:-]?\s*", "", topic, flags=re.I).strip()

        if not topic and intel["headings"]:
            for h in intel["headings"]:
                if not re.search(r"(original reel|breakdown|production|google flow|autopilot|intel)", h, re.I):
                    topic = h[:35].strip()
                    break

        if not topic:
            # Check user prompt keywords
            words = [w for w in first_prompt.split() if not w.startswith("http") and not w.startswith("<")]
            if words:
                topic = " ".join(words[:4])

        tag = creator or (f"({code})" if code else "")
        if topic:
            clean_topic = topic[:35].strip()
            return f"Reel: {clean_topic} {tag}".strip()
        elif tag:
            return f"Reel: Viral Content Breakdown {tag}".strip()
        else:
            return f"Reel: Autopilot Breakdown ({code or 'Video'})"

    # 2. YouTube
    if "youtube.com" in full_prompt or "youtu.be" in full_prompt:
        m_yt = re.search(r"(?:v=|youtu\.be/)([^&?/\s]+)", full_prompt)
        yt_id = m_yt.group(1) if m_yt else ""
        if "pdf" in full_prompt.lower() or "notes" in full_prompt.lower():
            return f"YouTube: Video Link to PDF Notes ({yt_id[:8]})"
        return f"YouTube: Video Breakdown & Plan ({yt_id[:8]})"

    # 3. Notion
    if "notion" in full_prompt.lower():
        if "sync" in full_prompt.lower() or "connect" in full_prompt.lower():
            return "Notion: Workspace Connection & DB Sync"
        return "Notion: Database & Template Integration"

    # 4. Canva
    if "canva" in full_prompt.lower():
        return "Canva: Browser Login & Auto-Design Integration"

    # 5. Govt / Udyog Aadhaar
    if "aadhar" in full_prompt.lower() or "brn" in full_prompt.lower() or "udhyog" in full_prompt.lower():
        return "Govt: Free Udyog Aadhaar & BRN Certificate Guide"

    # 6. Fallback based on first user prompt
    clean_p = re.sub(r"https?://\S+", "", first_prompt).strip()
    if clean_p:
        words = clean_p.split()[:5]
        summary = " ".join(words)
        return summary[:48].title()

    return current_title or "Chat Session"


def auto_rename_all(force: bool = False) -> int:
    """Scans and renames generic chats across annotations, db, and proto."""
    if not ANN_DIR.exists() or not DB_PATH.exists():
        return 0

    count = 0
    pbtxt_files = list(ANN_DIR.glob("*.pbtxt"))
    updates = {}

    for f in pbtxt_files:
        cid = f.stem
        text = f.read_text().strip()
        m_title = re.search(r'title:\s*"([^"]*)"', text)
        curr_title = m_title.group(1) if m_title else ""
        if force or is_generic_title(curr_title):
            new_title = generate_descriptive_title(cid, curr_title)
            if new_title and new_title != curr_title:
                updates[cid] = (new_title, text)

    if not updates:
        return 0

    # 1. Update Annotations
    for cid, (new_title, old_text) in updates.items():
        f = ANN_DIR / f"{cid}.pbtxt"
        if "title:" in old_text:
            new_text = re.sub(r'title:\s*"[^"]*"', f'title:"{new_title}"', old_text)
        else:
            new_text = f'title:"{new_title}"  ' + old_text
        f.write_text(new_text)

    # 2. Update DB
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        for cid, (new_title, _) in updates.items():
            c.execute("SELECT raw_summary FROM conversation_summaries WHERE conversation_id = ?;", (cid,))
            row = c.fetchone()
            new_raw = update_raw_summary_bytes(row[0] if row else None, new_title)
            c.execute(
                "UPDATE conversation_summaries SET title = ?, raw_summary = ? WHERE conversation_id = ?;",
                (new_title, new_raw, cid),
            )
        conn.commit()
        c.execute("PRAGMA wal_checkpoint(FULL);")
        conn.close()
    except Exception as e:
        print(f"[auto_rename] DB update error: {e}")

    # 3. Update PB
    if PB_PATH.exists():
        try:
            pb_data = bytearray(PB_PATH.read_bytes())
            for cid, (new_title, _) in updates.items():
                cid_bytes = cid.encode("utf-8")
                pos = pb_data.find(cid_bytes)
                if pos != -1:
                    val_tag_pos = pos + len(cid_bytes)
                    if val_tag_pos < len(pb_data) and pb_data[val_tag_pos] == 0x12:
                        old_val_len, val_start = decode_varint(pb_data, val_tag_pos + 1)
                        old_raw = pb_data[val_start : val_start + old_val_len]
                        if old_raw and old_raw[0] == 0x0A:
                            old_t_len, t_start = decode_varint(old_raw, 1)
                            rest = old_raw[t_start + old_t_len :]
                            new_t_bytes = new_title.encode("utf-8")
                            new_raw = b"\x0a" + encode_varint(len(new_t_bytes)) + new_t_bytes + rest
                            new_entry = b"\x12" + encode_varint(len(new_raw)) + new_raw
                            pb_data[val_tag_pos : val_start + old_val_len] = new_entry
            PB_PATH.write_bytes(pb_data)
        except Exception as e:
            print(f"[auto_rename] PB update error: {e}")

    print(f"[auto_rename] Successfully renamed {len(updates)} chats.")
    return len(updates)


if __name__ == "__main__":
    auto_rename_all()
