#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for neuro-caption-crafter.
Alex Hormozi & MrBeast Style Dynamic Active-Word Kinetic Subtitle Crafter for Satyanarayan Studio. Generates broadcast-grade .ass & .srt subtitle files featuring word-by-word electric gold active highlights, contextual emoji injection, and strict mobile safe zone clearance for 9:16 Shorts and Reels.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/neuro_captions.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
