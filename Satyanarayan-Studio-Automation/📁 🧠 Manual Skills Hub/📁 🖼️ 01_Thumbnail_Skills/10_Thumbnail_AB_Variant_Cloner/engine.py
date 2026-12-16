#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for viral-thumbnail-ab-variant-cloner.
3-Color Psychological Variant Factory for Satyanarayan Studio. Generates 3 distinct color-psychology variants (Electric Amber, Neon Cyan, Blood Crimson) for YouTube Studio Test & Compare.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/clone_thumbnail_variants.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
