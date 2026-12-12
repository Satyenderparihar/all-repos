#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for kinetic-dataviz-artist.
Vox & Dhruv Rathee Style Kinetic Data-Viz, Animated Compounding Curves & Counter Engine for Satyanarayan Studio. Procedurally renders high-contrast animated exponential curves, live financial count-ups, and progress bars directly to 1080p MP4 using Pillow and FFmpeg without heavy graphical dependencies.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_chart.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
