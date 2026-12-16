#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for infinite-shorts-generator.
1-Click Multi-Angle Infinite 9:16 Shorts/Reels Batch Engine for Satyanarayan Studio. Automatically decomposes any long-form video topic, article, or master explainer into 5 distinct viral 9:16 short-form scripts with different psychological hooks and complete production manifests (LINES.tsv, SHOTS.json, EDIT.json) conforming to Rule 1.6 isolation.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/batch_shorts.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
