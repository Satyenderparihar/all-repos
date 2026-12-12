#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for speed-ramp-motion-director.
Cinematic Velocity & Speed-Ramp Engine for Satyanarayan Studio. Ramps video clips from slow motion (0.3x) to fast whip pan (3.0x) with smooth non-linear cubic time-warping curves via FFmpeg setpts.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/apply_speed_ramp.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
