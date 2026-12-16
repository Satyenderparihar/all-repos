#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for subliminal-rapid-memory-flashback.
0.8s 6-Frame Memory Flash & Shutter Slam Engine for Satyanarayan Studio. Procedurally renders 6 rapid-fire archival evidence frames synced to machine-gun camera shutters and vinyl scratches.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_memory_flash.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
