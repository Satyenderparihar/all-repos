#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for visual-hook-3s-matrix.
3-Second Explosive Visual Hook Opener Engine for Satyanarayan Studio. Procedurally renders high-retention 0-3s hook openers (Classified wax seal breach, countdown stopwatch, climax micro-flash) directly to 1080p MP4.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_visual_hook.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
