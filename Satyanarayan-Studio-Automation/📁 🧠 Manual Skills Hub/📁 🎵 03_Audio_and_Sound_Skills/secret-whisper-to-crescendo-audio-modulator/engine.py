#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for secret-whisper-to-crescendo-audio-modulator.
ASMR Mystery Whisper to Crescendo Boom for Satyanarayan Studio. Modulates voiceover gain and spectral filtering dynamically between intimate ASMR secret whispers and explosive revelatory booms.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/modulate_whisper_crescendo.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
