#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for binge-outro-architect.
YouTube Outro & Binge-Loop Session Watch-Time Engine for Satyanarayan Studio. Crafts seamless cliffhanger bridges into the next video and calculates exact 1080p YouTube Studio End-Screen coordinates to eliminate the 80% viewer drop-off in final 15 seconds.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/outro_builder.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
