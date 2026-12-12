#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for cinematic-letterbox-aspect-morpher.
Dynamic 2.39:1 CinemaScope Aspect Ratio Morph for Satyanarayan Studio. Smoothly morphs top and bottom black letterbox bars between 16:9 and 2.39:1 during high-stakes emotional scenes.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_letterbox_morph.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
