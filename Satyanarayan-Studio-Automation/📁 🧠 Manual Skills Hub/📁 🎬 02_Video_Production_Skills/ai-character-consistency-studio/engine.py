#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for ai-character-consistency-studio.
Master Consistent Host Face & Multi-Expression Prompt Engine for Satyanarayan Studio. Locks real creator identity across 7 signature documentary poses (Investigator, Pointing, Shocked, Financial Analyst, Thinking, Warning, Tech Explainer) for Google Flow (Nano Banana 2.1 & Imagen 3) with zero AI facial distortion and dedicated negative space for text and charts.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/character_pose_builder.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
