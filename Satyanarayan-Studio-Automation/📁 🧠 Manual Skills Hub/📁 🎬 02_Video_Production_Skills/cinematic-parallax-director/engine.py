#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for cinematic-parallax-director.
3D Multi-Plane Parallax Camera & 2.5D Depth Engine for Satyanarayan Studio. Procedurally composites background, subject, and foreground visual layers into smooth, cinematic parallax camera moves (push-in, slow drift, float rise) directly to 1080p MP4 without After Effects or Blender.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/parallax_camera.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
