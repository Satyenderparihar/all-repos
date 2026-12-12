#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for forensic-xray-scanner.
Johnny Harris Holographic X-Ray & Blueprint Scanner for Satyanarayan Studio. Procedurally renders 1080p MP4 holographic x-ray blueprint scanner wipes over documents, currency notes, and contracts to reveal hidden forensic evidence.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_xray_scan.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
