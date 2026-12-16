#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for multi-panel-collage-director.
Vox 3-Way Dynamic Split-Screen Director for Satyanarayan Studio. Procedurally composites 3-panel dynamic layouts (Left: Evidence Card, Right-Top: Photo, Right-Bottom: Headline/Counter) directly to 1080p MP4.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_split_collage.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
