#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for dopamine-micro-reward-cadence.
Neuroscience 7-Second Reward Loop Engine for Satyanarayan Studio. Injects a 4-beat cadence (Tension -> Aha Reward -> Plot Complication -> Tease) every 7-10 seconds.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/audit_dopamine_cadence.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
