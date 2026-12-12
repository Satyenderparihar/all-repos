#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for multilingual-dub-director.
1 Video = 4 Languages Multi-Audio Dubbing Engine for Satyanarayan Studio. Translates scripts into English, Spanish, and Portuguese, and configures Cartesia TTS neural voices for YouTube Multi-Language Audio tracks.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/multilingual_dub.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
