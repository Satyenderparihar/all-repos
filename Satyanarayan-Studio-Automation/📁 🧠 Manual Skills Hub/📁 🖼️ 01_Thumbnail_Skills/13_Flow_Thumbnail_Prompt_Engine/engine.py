#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for flow-thumbnail-prompt-engine.
Master Google Flow Thumbnail Prompt Generator for Satyanarayan Studio. Synthesizes creator consistency, 85mm prime optics, chiaroscuro rim lighting, high-contrast negative space safe zones, hero curiosity props, and color psychology into broadcast-grade Google Flow (Nano Banana 2.1 & Imagen 3) thumbnail prompts.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/generate_flow_thumbnail_prompt.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
