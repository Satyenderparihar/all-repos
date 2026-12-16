#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for micro-teaser-trailer-cutter.
15-Second Pre-Launch Teaser Trailer Cutter for Satyanarayan Studio. Cuts rapid 10-15s vertical clips from master videos formatted for WhatsApp Status and Instagram Stories to generate pre-launch momentum.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/cut_teaser.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
