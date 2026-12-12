#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for magnates-3d-documentary-camera.
Magnates Media & Lemmino 2.5D Isometric 3D Space, tilt-shift lens blur, floating evidence cards in 3D perspective, and camera orbits over tabletop surfaces using pure Python (Pillow, NumPy) and FFmpeg.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_3d_camera.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
