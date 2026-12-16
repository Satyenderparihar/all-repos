#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for ai-camera-lens-optics-director.
Hyper-Realistic AI Lens Optics Engine for Satyanarayan Studio. Injects authentic focal lengths (85mm f/1.2, 35mm anamorphic, volumetric god-rays) into Google Flow prompts to eliminate plastic AI looks.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/inject_lens_optics.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
