#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for dopamine-sound-sweetener.
Tactile ASMR & Micro-Acoustic Foley Sweetener Engine for Satyanarayan Studio. Procedurally synthesizes high-definition tactile sweeteners (mechanical keyboard click, camera shutter, paper rustle, metallic coin ring, deep 808 sub-bass drop) using pure mathematical wave synthesis with zero dependencies.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/synth_sweetener.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
