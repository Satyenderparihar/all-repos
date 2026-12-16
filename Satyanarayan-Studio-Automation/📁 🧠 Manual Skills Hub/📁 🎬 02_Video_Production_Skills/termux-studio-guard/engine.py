#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for termux-studio-guard.
Automated Termux background persistence, system wake-lock management, network disconnect/reconnect auto-resume watchdog, memory/disk cache cleaner, and render supervisor for Satyanarayan Mobile Studio. Use when the user requests "guard", "termux-guard", "wake lock", "background me chalao", "auto resume", "cache clean", "memory free", or "studio guard".
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/studio_guard.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
