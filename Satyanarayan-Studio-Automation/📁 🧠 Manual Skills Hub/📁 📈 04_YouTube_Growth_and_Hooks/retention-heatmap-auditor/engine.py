#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for retention-heatmap-auditor.
Audience Retention Heatmap & Drop-Off Auditor for Satyanarayan Studio. Pre-scans scripts and edit timelines to predict viewer drop-off points, detect visual holds (>2.2s), and prescribe micro-pacing fixes to guarantee 70%+ retention.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/retention_auditor.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
