#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for viral-niche-scout.
1M+ Views Topic Intelligence & Competitor Gap Scout for Satyanarayan Studio. Identifies high-demand, low-competition evergreen topics across Dark Psychology, Financial Exposés, and Personal Evolution with Viral Probability Index (VPI) scoring and proven differentiation angles.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/niche_scout.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
