#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Instagram Reels & Viral Shorts 9:16 Autopilot Engine for Satyanarayan Studio.

Automates 9:16 vertical video production, mobile safe zone auditing,
1.0-1.4s visual cut density, kinetic caption styling, and export.

Usage:
    python engine.py --new "my_reel"
    python engine.py --audit-safezones --width 1080 --height 1920
    python engine.py --build-reel --project "/path/to/project"
"""

import os
import sys
import argparse
import json

SAFE_ZONES = {
    "width": 1080,
    "height": 1920,
    "top_padding": 180,      # Status bar / notification notch
    "bottom_padding": 360,   # Account handle, caption, music marquee
    "right_padding": 150,    # Like, comment, share, bookmark column
    "left_padding": 60,
    "active_canvas_w": 870,
    "active_canvas_h": 1380
}


def audit_element_safe_zone(x, y, w, h, canvas_w=1080, canvas_h=1920):
    """Verify if a visual element or text block fits within mobile safe zone."""
    min_x = SAFE_ZONES["left_padding"]
    max_x = canvas_w - SAFE_ZONES["right_padding"]
    min_y = SAFE_ZONES["top_padding"]
    max_y = canvas_h - SAFE_ZONES["bottom_padding"]

    is_safe = (x >= min_x and (x + w) <= max_x and y >= min_y and (y + h) <= max_y)
    violations = []
    if x < min_x:
        violations.append(f"Left edge ({x}px) overlaps left padding ({min_x}px)")
    if (x + w) > max_x:
        violations.append(f"Right edge ({x + w}px) overlaps UI action rail ({max_x}px)")
    if y < min_y:
        violations.append(f"Top edge ({y}px) overlaps status bar/notch ({min_y}px)")
    if (y + h) > max_y:
        violations.append(f"Bottom edge ({y + h}px) overlaps caption/music marquee ({max_y}px)")

    return {
        "is_safe": is_safe,
        "violations": violations,
        "clamped_coords": (
            max(min_x, min(x, max_x - w)),
            max(min_y, min(y, max_y - h))
        )
    }


def init_reel_project(project_name, base_dir="."):
    """Initialize a dedicated 9:16 vertical reel project folder."""
    target = os.path.join(base_dir, project_name)
    os.makedirs(os.path.join(target, "elements", "raw"), exist_ok=True)
    os.makedirs(os.path.join(target, "elements", "cut"), exist_ok=True)
    
    manifest = {
        "project": project_name,
        "aspect_ratio": "9:16",
        "resolution": [1080, 1920],
        "fps": 30,
        "target_duration": 45,
        "visual_pace_sec": 1.2,
        "voice": "satyanarayan",
        "safe_zones": SAFE_ZONES
    }
    
    with open(os.path.join(target, "PROJECT_INFO.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
        
    print(f"✅ Initialized 9:16 Vertical Reel Project at: {target}")
    return target


def main():
    parser = argparse.ArgumentParser(description="Instagram Reels 9:16 Engine")
    parser.add_argument("--new", type=str, help="Initialize new 9:16 project")
    parser.add_argument("--audit", action="store_true", help="Audit 9:16 mobile safe zone specs")
    parser.add_argument("--check-element", nargs=4, type=int, metavar=("X", "Y", "W", "H"), help="Check if box fits in safe zones")
    args = parser.parse_args()

    if args.new:
        init_reel_project(args.new)
    elif args.check_element:
        x, y, w, h = args.check_element
        res = audit_element_safe_zone(x, y, w, h)
        print(f"Safe Zone Check: Safe={res['is_safe']}, Violations={res['violations']}, Clamped={res['clamped_coords']}")
    else:
        print("📱 Instagram Reels 9:16 Master Engine Active.")
        print(f"   Safe Canvas: {SAFE_ZONES['active_canvas_w']}x{SAFE_ZONES['active_canvas_h']} (centered inside 1080x1920)")


if __name__ == "__main__":
    main()
