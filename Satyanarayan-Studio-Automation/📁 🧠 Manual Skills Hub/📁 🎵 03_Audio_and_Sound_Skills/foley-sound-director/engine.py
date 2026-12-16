#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for foley-sound-director.
Broadcast Audio Engineering, Cinematic Foley SFX & Dynamic Mixing Engine for Satyanarayan Studio. Automatically analyzes scripts and shot timings to generate rich cues.tsv files featuring tactile Foley hits (paper tears, rubber stamps, cash clinks, whooshes, sub-bass risers) with dynamic music ducking (-18dB) and professional -14 LUFS mastering.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/foley_autocues.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
