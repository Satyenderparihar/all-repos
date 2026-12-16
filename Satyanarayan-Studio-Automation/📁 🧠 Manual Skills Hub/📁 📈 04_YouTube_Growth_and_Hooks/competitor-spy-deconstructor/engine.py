#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for competitor-spy-deconstructor.
Viral competitor video formula, pacing, and keyword reverse-engineering engine for Satyanarayan Studio. Extracts hook anatomy, cut cadence, and emotional keywords, generating a 10x Differentiated Outranking Master Blueprint.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/spy_deconstruct.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
