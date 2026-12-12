#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for smart-archive-harvester.
100% Free Public Domain & Historical B-Roll Harvester for Satyanarayan Studio. Automatically analyzes scripts to map lines to verified copyright-free archives (Library of Congress, NASA, Prelinger, Wikimedia Commons) with zero copyright strike risk.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/archive_harvester.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
