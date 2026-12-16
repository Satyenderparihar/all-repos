#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for viral-audio-teaser-podcaster.
Audio-First Micro-Teaser & Spotify/Trailer Cutter for Satyanarayan Studio. Cuts 15-second high-impact audio trailers from master mixes with procedural risers and curiosity vacuum cuts for WhatsApp Status and Instagram Broadcast channels.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/cut_audio_teaser.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
