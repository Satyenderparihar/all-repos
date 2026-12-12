#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for hollywood-epic-taiko-drummer.
Hans Zimmer Cinematic Percussion & Brass Stabs for Satyanarayan Studio. Procedurally synthesizes deep Taiko drum rolls, brass horn-of-doom stabs, and 30Hz sub-bass.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/synth_taiko_epic.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
