#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for playlist-binge-architect.
Algorithmic Multi-Video Session Lock Engine for Satyanarayan Studio. Configures 3-video triangle curiosity bridges to maximize channel session watch-time.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/build_binge_loop.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
