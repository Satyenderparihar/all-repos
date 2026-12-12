#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for ab-split-test-factory.
Automated 3-Way A/B/C Video Hook & Thumbnail Variant Factory for YouTube Studio Test & Compare. Generates 3 distinct psychological thumbnail variants (Emotion Focus, Prop Focus, Bold Box Minimalist) and 3 video hook variations.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/generate_split_tests.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
