#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for community-viral-quizzer.
YouTube Community Tab Image Quiz & Poll Engine for Satyanarayan Studio. Generates 1080x1080 square visual quiz cards and high-curiosity poll dilemmas to capture algorithmic feed impressions and convert casual viewers into subscribers.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_quiz_card.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
