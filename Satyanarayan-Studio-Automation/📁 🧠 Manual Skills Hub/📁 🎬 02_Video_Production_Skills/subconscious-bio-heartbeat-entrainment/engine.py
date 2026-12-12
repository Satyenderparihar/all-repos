#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for subconscious-bio-heartbeat-entrainment.
Acoustic Heart-Rate Synchronization Engine for Satyanarayan Studio. Synthesizes a 60-to-115 BPM accelerating auditory bio-entrainment pulse that entrains the viewer's heartbeat.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/synth_bio_heartbeat.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
