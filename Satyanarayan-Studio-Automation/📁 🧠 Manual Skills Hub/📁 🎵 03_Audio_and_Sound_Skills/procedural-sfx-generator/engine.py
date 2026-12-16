#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for procedural-sfx-generator.
Procedural Sound & Foley SFX Synthesizer for Satyanarayan Studio. Synthesizes custom WAV sound effects (sub-bass drops, whoosh air sweeps, suspense heartbeats, 8-bit coins) directly from code using pure math with zero dependencies.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/generate_sfx.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
