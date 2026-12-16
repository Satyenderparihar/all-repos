#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fast_cache.py:
Instant Fast-Index Cache & Auto-Tracking Engine for Satyanarayan Studio.

Eliminates all repeated directory scans and disk walks.
Maintains a precomputed microsecond index: ~/.gemini/config/skills_fast_index.json
"""

import os
import sys
import json
import time

from pathlib import Path
ROOT = next((p for p in Path(__file__).resolve().parents if (p / "studio.py").exists()), Path(__file__).resolve().parents[2])
CACHE_FILE = os.path.expanduser("~/.gemini/config/skills_fast_index.json")
HUB_PHONE = "/storage/emulated/0/Satyanarayan-Studio-Automation/📁 🧠 Manual Skills Hub"
HUB_LOCAL = str(ROOT / "📁 🧠 Manual Skills Hub") if (ROOT / "📁 🧠 Manual Skills Hub").is_dir() else os.path.expanduser("~/.gemini/config/manual_skills_hub")
SKILLS_ACTIVE = os.path.expanduser("~/.gemini/config/skills")
CREATOR_SHEETS_DIR = str(ROOT / "📁 🎨 Style Reference Assets" / "🎭 Host and Character Sheets")

CATEGORIES = [
    "📁 🖼️ 01_Thumbnail_Skills",
    "📁 🎬 02_Video_Production_Skills",
    "📁 🎵 03_Audio_and_Sound_Skills",
    "📁 📈 04_YouTube_Growth_and_Hooks",
    "📁 🛠️ 05_Engineering_and_Architecture_Skills",
    "📁 🩺 06_Self_Healing_and_Error_Doctor_Skills",
]

STATIC_SHEET_IDS = {
    "face_portrait_close_up.jpg": "05c6494e-aacb-4825-94d6-0af0e13acb6b",
    "master_turnaround_sheet.jpg": "ca4bf6b0-1f82-43d0-aa25-30079b46fd93"
}

def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return build_cache()

def build_cache():
    start = time.time()
    index = {
        "version": "1.0.0",
        "last_updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "character_sheets": {},
        "core_tools": {},
        "categories": {},
        "skills_lookup": {}
    }

    # 1. Character Sheets
    if os.path.exists(CREATOR_SHEETS_DIR):
        for fname in os.listdir(CREATOR_SHEETS_DIR):
            fpath = os.path.join(CREATOR_SHEETS_DIR, fname)
            media_id = STATIC_SHEET_IDS.get(fname, "")
            index["character_sheets"][fname] = {
                "local_path": fpath,
                "flow_media_id": media_id,
                "size_kb": round(os.path.getsize(fpath) / 1024, 1)
            }

    # 2. Category Suites
    for cat in CATEGORIES:
        cat_local = os.path.join(HUB_LOCAL, cat)
        cat_phone = os.path.join(HUB_PHONE, cat)
        index["categories"][cat] = {
            "local_path": cat_local,
            "phone_path": cat_phone,
            "skills": []
        }
        
        if os.path.exists(cat_local):
            for item in sorted(os.listdir(cat_local)):
                item_path = os.path.join(cat_local, item)
                if os.path.isdir(item_path):
                    skill_entry = {
                        "name": item,
                        "category": cat,
                        "local_dir": item_path,
                        "scripts": []
                    }
                    # Check for executable scripts inside
                    for root, _, files in os.walk(item_path):
                        for f in files:
                            if f.endswith(".py"):
                                skill_entry["scripts"].append(os.path.join(root, f))
                                
                    index["categories"][cat]["skills"].append(item)
                    index["skills_lookup"][item] = skill_entry

    # 3. Core Quick-Dispatch Executables
    thumb_cat = os.path.join(HUB_LOCAL, "📁 🖼️ 01_Thumbnail_Skills")
    audio_cat = os.path.join(HUB_LOCAL, "📁 🎵 03_Audio_and_Sound_Skills")
    growth_cat = os.path.join(HUB_LOCAL, "📁 📈 04_YouTube_Growth_and_Hooks")
    index["core_tools"] = {
        "engine_01_thumbnail_autopilot": os.path.join(thumb_cat, "auto_flow_thumbnail.py"),
        "engine_01_one_click_thumbnail": os.path.join(thumb_cat, "14_One_Click_Zero_Collision_Thumbnail_Engine/one_click_thumbnail_master.py"),
        "engine_02_video_production": str(ROOT / "studio.py"),
        "engine_03_audio_mixer": os.path.join(audio_cat, "master_audio_mixer.py"),
        "engine_04_growth_and_hooks": os.path.join(growth_cat, "master_growth_engine.py"),
        "thumbnail_16x9": os.path.join(thumb_cat, "01_Master_16x9_Thumbnail_Engine/thumbnail.py"),
        "reel_cover_9x16": os.path.join(thumb_cat, "02_Master_9x16_Reel_Shorts_Cover/reel_cover.py"),
        "flow_prompt_engine": os.path.join(SKILLS_ACTIVE, "flow-thumbnail-prompt-engine/scripts/generate_flow_thumbnail_prompt.py"),
    }

    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

    elapsed = (time.time() - start) * 1000
    print(f"⚡ Fast-Index Cache built in {elapsed:.1f}ms! Total skills: {len(index['skills_lookup'])}")
    return index

def get_skill(name):
    cache = load_cache()
    # Exact match
    if name in cache["skills_lookup"]:
        return cache["skills_lookup"][name]
    # Substring match
    for k, v in cache["skills_lookup"].items():
        if name.lower() in k.lower():
            return v
    return None

def main():
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "refresh":
            build_cache()
        elif cmd == "get" and len(sys.argv) > 2:
            res = get_skill(sys.argv[2])
            print(json.dumps(res, indent=2) if res else "Not found")
        elif cmd == "sheets":
            cache = load_cache()
            print(json.dumps(cache["character_sheets"], indent=2))
        elif cmd == "tools":
            cache = load_cache()
            print(json.dumps(cache["core_tools"], indent=2))
    else:
        build_cache()

if __name__ == "__main__":
    main()
