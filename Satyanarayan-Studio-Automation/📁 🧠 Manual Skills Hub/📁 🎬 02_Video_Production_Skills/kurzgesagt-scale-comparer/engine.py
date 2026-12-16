#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for kurzgesagt-scale-comparer.
Exponential Size & Money Comparison Engine for Satyanarayan Studio. Procedurally renders 1080p MP4 smooth exponential zoom comparisons (1x -> 10,000x -> 100,000,000x) with real-time HUD scale multipliers.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_scale_comparison.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
