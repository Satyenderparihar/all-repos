#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for youtube-long-to-3shorts-curiosity-funnel.
Long-form to 3-Shorts Curiosity Funnel Engine for Satyanarayan Studio. Automatically extracts 3 distinct 38s viral hooks from 10-minute explainers pointing directly to the 'Related Video' button.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/slice_curiosity_shorts.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
