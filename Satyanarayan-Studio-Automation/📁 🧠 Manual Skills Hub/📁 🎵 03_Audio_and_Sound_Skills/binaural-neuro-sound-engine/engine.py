#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for binaural-neuro-sound-engine.
Christopher Nolan Shepard Tone & 14Hz Binaural Acoustic Synthesis Engine for Satyanarayan Studio. Procedurally generates infinite ascending Shepard Tones, 14Hz Beta suspense beds, and accelerating cinematic heartbeats using pure mathematical wave synthesis with zero dependencies.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/synth_binaural.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
