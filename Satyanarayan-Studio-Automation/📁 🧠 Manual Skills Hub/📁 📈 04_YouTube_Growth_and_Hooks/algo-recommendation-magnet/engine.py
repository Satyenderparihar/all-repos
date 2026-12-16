#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for algo-recommendation-magnet.
YouTube Browse & Suggested Algorithm Optimization Engine for Satyanarayan Studio. Optimizes titles, semantic keyword clusters, first 30-second retention curves, and binge cliffhangers to trigger YouTube recommendation neural nets.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/optimize_algo.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
