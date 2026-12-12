#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for youtube-ctr-neural-simulator.
Computer Vision Eye-Tracking & Mobile Feed Contrast/Saliency Heatmap Simulator for Satyanarayan Studio. Simulates YouTube mobile dark-mode feeds with competitor thumbnails, computes spectral/luminance visual saliency heatmaps, and tests 0.3-second glance attention capture with Feed Dominance scoring.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/simulate_feed.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
