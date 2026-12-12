#!/usr/bin/env python3
"""
scripts/inject_easter_egg.py — Timestamp Easter Egg & 100%+ Retention Hacker
Part of Satyanarayan Studio: easter-egg-rewatch-booster

Injects a 0.4s subtle visual easter egg into EDIT.json and crafts a high-curiosity
pinned comment to drive viewer re-watches and push Average Percentage Viewed > 100%.
"""

import os
import sys
import json
import argparse

def inject_easter_egg(edit_path, timestamp="01:14", secret_code="#702_CLASSIFIED"):
    if not os.path.exists(edit_path):
        print(f"Error: {edit_path} not found", file=sys.stderr)
        return False
        
    with open(edit_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    scenes = data.get("scenes", [])
    if len(scenes) >= 3:
        target_scene = scenes[len(scenes) // 2]
        items = target_scene.get("items", [])
        items.append({
            "type": "easter_egg",
            "text": secret_code,
            "slot": "corner_micro",
            "at": 0.5,
            "opacity": 0.45
        })
        
    with open(edit_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    # Generate Pinned Comment
    pinned_comment = (
        f"📌 क्या किसी ने नोटिस किया कि {timestamp} पर बैकग्राउंड के कोने में क्या फ्लैश हुआ था? 😱 "
        f"अगर आपने वो सीक्रेट कोड डिकोड कर लिया है तो नीचे कमेंट में लिखिए... (देखते हैं किसका दिमाग सबसे तेज़ है!)"
    )
    
    report = {
        "edit_file": edit_path,
        "easter_egg_code": secret_code,
        "timestamp_target": timestamp,
        "viral_pinned_comment": pinned_comment,
        "retention_mechanic": "Rewind trigger: Rewatching forces YouTube algorithm to record >100% Session Retention."
    }
    
    print("\n" + "=" * 68)
    print("  💬 EASTER EGG REWATCH BOOSTER // 100%+ RETENTION HACK READY")
    print("=" * 68)
    print(f"  • Injected Code:     {secret_code}")
    print(f"  • Video Target Time: {timestamp}")
    print(f"  • Pinned Comment:    \"{pinned_comment}\"")
    print("=" * 68 + "\n")
    return report

def main():
    parser = argparse.ArgumentParser(description="Timestamp Easter Egg & 100%+ Retention Hacker")
    parser.add_argument("--edit", "-e", required=True, help="Path to EDIT.json")
    parser.add_argument("--time", "-t", default="01:14", help="Timestamp to claim in pinned comment")
    parser.add_argument("--code", "-c", default="#702_CLASSIFIED", help="Easter egg secret text")
    args = parser.parse_args()
    
    inject_easter_egg(args.edit, timestamp=args.time, secret_code=args.code)

if __name__ == "__main__":
    main()
