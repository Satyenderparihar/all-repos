#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for sub-bass-vacuum-sound-implosion.
Christopher Nolan Black Hole Audio Void for Satyanarayan Studio. Synthesizes an inward reverse audio suction vacuum followed by 0.2s pure silence and an explosive 35Hz sub-bass impact.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/synth_vacuum_implosion.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
