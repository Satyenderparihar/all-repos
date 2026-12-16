#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for easter-egg-rewatch-booster.
Timestamp Easter Egg & 100%+ Retention Hacker for Satyanarayan Studio. Injects a subtle 0.4s micro-visual easter egg into EDIT.json and crafts a high-curiosity pinned comment to drive viewer rewinds and push Average Percentage Viewed > 100%.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/inject_easter_egg.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
