#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for one-click-zero-collision-thumbnail-engine.
1-Click Zero-Collision Autopilot Master Thumbnail & Reel Cover Engine for Satyanarayan Studio. Guarantees 0% text collision with held props, watches, or creator hands, and exports both 16:9 YouTube 4K Master (<2MB) and 9:16 Shorts/Reels Cover in under 5 seconds with a single command.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "one_click_thumbnail_master.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
