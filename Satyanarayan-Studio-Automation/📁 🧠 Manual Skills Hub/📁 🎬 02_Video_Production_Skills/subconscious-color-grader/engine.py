#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for subconscious-color-grader.
Psychological Emotion & Mood Color Grader for Satyanarayan Studio. Automatically applies cinematic mood-based color grading profiles (Dark Psychology Noir, Scam Alert Crimson, Golden Truth, Vintage Paper) via FFmpeg.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/apply_color_grade.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
