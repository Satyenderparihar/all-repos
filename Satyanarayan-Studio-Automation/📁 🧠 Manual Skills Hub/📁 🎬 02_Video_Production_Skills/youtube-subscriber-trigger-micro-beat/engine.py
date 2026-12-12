#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for youtube-subscriber-trigger-micro-beat.
The 45% Runtime 'Aha-Moment' Subscribe Hook for Satyanarayan Studio. Injects a non-intrusive 1.5s visual cue and sound chime right after major plot revelations without breaking narrator flow.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/plan_subscribe_trigger.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
