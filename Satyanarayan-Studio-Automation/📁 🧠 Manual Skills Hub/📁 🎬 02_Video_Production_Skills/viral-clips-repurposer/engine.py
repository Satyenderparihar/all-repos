#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for viral-clips-repurposer.
Automated 16:9 Landscape to 9:16 Vertical Video Repurposing Engine for Satyanarayan Studio. Takes master widescreen documentary videos and extracts high-retention 30-60 second clips, converting them into 1080x1920 vertical format using professional Gaussian blurred wings or smart center cropping with full mobile safe zone clearance for YouTube Shorts and Instagram Reels.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/repurpose_clip.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
