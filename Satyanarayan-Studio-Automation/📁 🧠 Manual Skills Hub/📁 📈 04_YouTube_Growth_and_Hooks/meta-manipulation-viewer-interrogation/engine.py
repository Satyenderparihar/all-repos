#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for meta-manipulation-viewer-interrogation.
Direct Fourth-Wall Psychological Interrogation for Satyanarayan Studio. Crafts spoken prose and on-screen typography that directly addresses the viewer's immediate physical reality and cognitive focus.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/craft_meta_interrogation.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
