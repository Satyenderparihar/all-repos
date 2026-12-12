#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for shorts-to-longform-funnel.
Shorts-to-Long Video Traffic Siphon Engine for Satyanarayan Studio. Automatically decomposes long-form videos into 38s curiosity-trap Shorts engineered to funnel viewers to the YouTube 'Related Video' button.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/build_shorts_funnel.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
