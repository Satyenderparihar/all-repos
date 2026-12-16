#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for cinematic-sound-bed-mixer.
Dynamic Sidechain Ducking & -14 LUFS Audio Master for Satyanarayan Studio. Automatically ducks background music by -18dB during voiceover, elevates it during pauses, and masters the final audio mix to YouTube's broadcast -14 LUFS standard.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/mix_sound_bed.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
