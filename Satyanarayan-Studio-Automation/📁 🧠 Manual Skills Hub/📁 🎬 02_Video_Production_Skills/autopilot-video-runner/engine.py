#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for autopilot-video-runner.
The ultimate 1-click end-to-end automated video production engine for Satyanarayan Studio. Takes any topic, concept, or raw notes and autonomously executes the complete pipeline without manual intervention — from script drafting and Satyanarayan Verma neural voiceover to Google Flow asset generation, chroma keying, 1.1s visual beat timeline assembly, -14 LUFS audio mastering, and final 1080p rendering directly into the phone's gallery. Use when the user requests "autopilot video", "auto video", "one click video", "poora video bana do", "automatic video", "video generate karo", or simply provides a topic and asks to make a complete video.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/autopilot_runner.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
