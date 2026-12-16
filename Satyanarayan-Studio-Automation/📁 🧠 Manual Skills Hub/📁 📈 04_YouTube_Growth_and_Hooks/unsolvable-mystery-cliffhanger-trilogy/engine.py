#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for unsolvable-mystery-cliffhanger-trilogy.
Marvel/Netflix Connected Universe Lore Engine for Satyanarayan Studio. Formulates video scripts with cross-video Easter eggs and unresolved sub-mysteries to drive multi-video binge sessions.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/plan_universe_lore.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
