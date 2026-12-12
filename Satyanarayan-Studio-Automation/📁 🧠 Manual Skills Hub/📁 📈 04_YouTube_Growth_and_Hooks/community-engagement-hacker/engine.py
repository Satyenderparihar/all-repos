#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for community-engagement-hacker.
YouTube Algorithm Comment Velocity & Community Engagement Hacker for Satyanarayan Studio. Crafts high-psychology pinned comments, split-opinion ethical dilemmas, and viral 4-option Community Tab polls to maximize comment velocity and viewer interaction signals.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/community_hacker.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
