#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for forensic-evidence-animator.
Johnny Harris & Vox Style Forensic Evidence, Redaction & Classified Document Animator for Satyanarayan Studio. Procedurally renders sliding black censor bar reveals, distress rubber stamps (CONFIDENTIAL/CLASSIFIED), and yellow highlighter wipes directly to 1080p MP4.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/render_forensic.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
