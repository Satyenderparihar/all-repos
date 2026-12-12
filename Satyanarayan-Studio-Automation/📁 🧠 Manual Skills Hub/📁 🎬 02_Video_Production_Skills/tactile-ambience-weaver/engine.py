#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for tactile-ambience-weaver.
Cinematic Room Tone & Acoustic Bed Layering Engine for Satyanarayan Studio. Procedurally weaves multi-layered atmospheric tone beds (40Hz industrial drone, rain on glass, analog tape hiss, vinyl crackle) at -24dB beneath voiceover and music to deliver theater-grade spatial presence.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/ambience_weaver.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
