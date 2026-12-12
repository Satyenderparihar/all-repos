#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for visual-metaphor-architect.
Visual Metaphor & Cinematic Analogy Engine for Satyanarayan Studio. Translates dry, abstract, or complex script concepts (inflation, compounding, dopamine, debt) into visceral physical objects and scenes (over-pumped red balloon, melting ice note, Skinner box, snowball avalanche) for Google Flow prompt blueprints.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/metaphor_builder.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
