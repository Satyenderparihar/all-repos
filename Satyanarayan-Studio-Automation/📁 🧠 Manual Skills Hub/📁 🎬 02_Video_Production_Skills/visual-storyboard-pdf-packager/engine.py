#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for visual-storyboard-pdf-packager.
1-Click Director's Pitch & Mobile Preview Deck for Satyanarayan Studio. Generates responsive visual HTML and PDF contact sheets of entire video project shot sequences.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/export_storyboard.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
