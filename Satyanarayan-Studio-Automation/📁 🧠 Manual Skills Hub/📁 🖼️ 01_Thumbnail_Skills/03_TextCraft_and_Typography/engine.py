#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for 03_TextCraft_and_Typography.
Satyanarayan Studio Production Engine

Supports both:
1. Full image typography rendering with viral styles (volumetric_glow, dual_tone_pill, massive_3d_block)
2. Text scoring and suggestion analysis via textcraft.py
"""
import os
import sys
import subprocess

DIR = os.path.dirname(os.path.abspath(__file__))
RENDER_SCRIPT = os.path.join(DIR, "viral_textcraft_engine.py")
SCORE_SCRIPT = os.path.join(DIR, "textcraft.py")

def main():
    # If called with score/suggest keywords, route to scoring engine
    if len(sys.argv) > 1 and sys.argv[1] in ("score", "suggest"):
        res = subprocess.run([sys.executable, SCORE_SCRIPT, *sys.argv[1:]])
        sys.exit(res.returncode)
        
    # Otherwise route to viral typography rendering engine
    res = subprocess.run([sys.executable, RENDER_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
