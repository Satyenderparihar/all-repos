#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for youtube-title-seo-strategist.
High-CTR YouTube Title, SEO & A/B Testing Strategist for Satyanarayan Studio. Crafts MrBeast & Veritasium grade clickable titles strictly calibrated for mobile truncation (<50 chars), enforces the Inviolable Thumbnail-Title Synergy Law (zero repetition), and generates complete YouTube Studio "Test & compare" A/B test packages with optimized search tags.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/title_seo_generator.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
