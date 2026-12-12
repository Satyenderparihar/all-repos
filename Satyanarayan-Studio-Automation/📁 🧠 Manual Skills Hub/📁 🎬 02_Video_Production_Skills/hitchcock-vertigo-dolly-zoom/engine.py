#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for hitchcock-vertigo-dolly-zoom.
The World-Bending Dolly Zoom / Zolly Engine for Satyanarayan Studio. Procedurally renders 1080p MP4 Alfred Hitchcock vertigo dolly zooms (foreground constant, background stretches).
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_dolly_zoom.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
