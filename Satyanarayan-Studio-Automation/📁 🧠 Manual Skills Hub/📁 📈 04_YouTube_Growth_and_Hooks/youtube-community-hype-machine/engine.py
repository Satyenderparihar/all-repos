#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for youtube-community-hype-machine.
Day 1 Velocity & Algorithmic Hype Engine for Satyanarayan Studio. Generates 48-hour pre-launch community posts with viral polls, 2-hour launch countdowns, pinned debate comments, and 1080x1080 teaser cards.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/generate_hype_kit.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
