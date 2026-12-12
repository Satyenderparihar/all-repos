#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for analog-radio-intercom-filter.
Walkie-Talkie, 911 Dispatch & Military Radio Audio DSP for Satyanarayan Studio. Procedurally processes voiceover audio into authentic walkie-talkie / police dispatch with bandpass EQ, static noise, and mic-click beeps.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/apply_radio_dsp.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
