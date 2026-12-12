#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""autopilot_runner.py — High-Level Autonomous Pipeline Orchestrator.
Supervises end-to-end video execution with automatic error handling,
wake-lock persistence, and clean gallery delivery.
"""

import os
import sys
import subprocess
import time
import argparse

VOICE_USER = "satyanarayan"

def run_cmd(cmd, desc, critical=True):
    print(f"🚀 [Autopilot] {desc}...")
    start = time.time()
    res = subprocess.run(cmd, shell=True, text=True, capture_output=True)
    dur = round(time.time() - start, 1)
    if res.returncode != 0:
        print(f"⚠️ [Autopilot] Warning during: {desc} ({dur}s)")
        print(res.stderr or res.stdout)
        if critical:
            sys.exit(1)
        return False
    print(f"✅ [Autopilot] {desc} completed in {dur}s.")
    return True

def ensure_wake_lock():
    try:
        subprocess.run("termux-wake-lock", shell=True, check=False)
        print("🛡️ [Autopilot] termux-wake-lock active.")
    except Exception:
        pass

def main():
    parser = argparse.ArgumentParser(description="Autopilot Video Pipeline Runner")
    parser.add_argument("--slug", required=True, help="Project slug")
    parser.add_argument("--aspect", default="16:9", choices=["16:9", "9:16"], help="Aspect ratio")
    parser.add_argument("--style", default="box", help="Creative visual style")
    args = parser.parse_args()

    ensure_wake_lock()

    # Step 1: Check if project directory exists
    if not os.path.exists(args.slug):
        run_cmd(f"python studio.py new {args.slug} --aspect {args.aspect}", "Creating project")

    os.chdir(args.slug)

    # Step 2: Voiceover synthesis
    run_cmd(f"python studio.py voice --voice {VOICE_USER}", "Synthesizing voiceover")

    # Step 3: Plan and prompts
    run_cmd(f"python studio.py plan --style {args.style} --pace fast", "Generating plan")
    run_cmd("python studio.py prompts", "Validating prompts")

    # Step 4: Asset Generation & Keying
    run_cmd("python studio.py generate", "Generating AI visual assets", critical=False)
    run_cmd("python studio.py key", "Keying cutout props")

    # Step 5: Check and Contact Sheet
    run_cmd("python studio.py check", "Running QA checks")
    run_cmd("python studio.py sheet", "Generating visual contact sheet")

    # Step 6: Audio Mix & Master Render
    run_cmd("python studio.py mix --autocues", "Mastering -14 LUFS sound mix")
    run_cmd("python studio.py render", "Rendering final 1080p master video")

    print("\n🎉 [Autopilot] Production 100% complete! Output ready in Gallery & Downloads.")

if __name__ == "__main__":
    main()
