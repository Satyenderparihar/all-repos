#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for retention-cliffhanger-writer.
Psychological Open-Loops & Mid-Roll Re-Hook Engine for Satyanarayan Studio. Automatically analyzes scripts and injects 3 high-tension open loops (45s Anchor, 2m30s Re-Hook, Climax Bridge) to eliminate mid-roll viewer drop-offs.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/inject_cliffhangers.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
