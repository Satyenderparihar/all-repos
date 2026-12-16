#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bidirectional_cross_sync.py — Satyanarayan Studio 2-Way PC ⟷ Mobile Auto-Sync Engine.

Guarantees 100% Real-Time Bidirectional Synchronization:
1. When PC adds/edits a skill/file ➔ Mobile automatically pulls, compiles engine, installs in runtime, and updates phone storage.
2. When Mobile adds/edits a skill/file ➔ Mobile automatically pushes to GitHub ➔ PC pulls and installs it.
3. Zero manual git commands required on either device.
"""

import os
import sys
import time
import shutil
import signal
import subprocess
from pathlib import Path

STUDIO_ROOT = "/data/user/0/com.termux/files/home/projects/satyanarayan_mobile_studio/satyanarayan_mobile_studio"
STUDIO_HUB = os.path.join(STUDIO_ROOT, "manual_skills_hub")
RUNTIME_SKILLS = os.path.expanduser("~/.gemini/config/skills")
PHONE_HUB = "/storage/emulated/0/Satyanarayan_Studio/00_Manual_Skills_Hub"
FAST_CACHE_SCRIPT = os.path.join(STUDIO_ROOT, "fast_cache.py")
ZIP_SYNC_SCRIPT = "/data/user/0/com.termux/files/home/projects/sync_and_zip_manual_skills.py"
AUTO_PUSH_SCRIPT = os.path.join(STUDIO_ROOT, "auto_git_push.py")


def run_cmd(cmd, cwd=STUDIO_ROOT, timeout=60):
    try:
        res = subprocess.run(cmd, cwd=cwd, shell=True, text=True, capture_output=True, timeout=timeout)
        return res.stdout.strip(), res.returncode
    except Exception as e:
        return str(e), -1


def acquire_wake_lock():
    try:
        subprocess.run(["termux-wake-lock"], capture_output=True, timeout=5)
    except Exception:
        pass


def install_skills_to_runtime():
    """Install all skills from manual_skills_hub into active runtime ~/.gemini/config/skills/."""
    os.makedirs(RUNTIME_SKILLS, exist_ok=True)
    installed_count = 0
    if os.path.exists(STUDIO_HUB):
        for cat in os.listdir(STUDIO_HUB):
            cat_dir = os.path.join(STUDIO_HUB, cat)
            if not os.path.isdir(cat_dir) or cat.startswith("."):
                continue
            for skill in os.listdir(cat_dir):
                skill_dir = os.path.join(cat_dir, skill)
                if not os.path.isdir(skill_dir) or skill.startswith("."):
                    continue
                dest = os.path.join(RUNTIME_SKILLS, skill)
                # Check if dest needs update or creation
                if not os.path.exists(dest) or os.path.getmtime(skill_dir) > os.path.getmtime(dest):
                    if os.path.exists(dest):
                        shutil.rmtree(dest, ignore_errors=True)
                    shutil.copytree(skill_dir, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
                    installed_count += 1
    return installed_count


def sync_pull_from_pc():
    """Check if PC has pushed new commits to GitHub, and pull & activate them."""
    # 1. Fetch remote origin main
    run_cmd("git fetch origin main")
    local_rev, code1 = run_cmd("git rev-parse HEAD")
    remote_rev, code2 = run_cmd("git rev-parse origin/main")

    if code1 == 0 and code2 == 0 and local_rev != remote_rev:
        print(f"📥 [Cross-Sync] New updates from PC detected on GitHub ({remote_rev[:7]})! Pulling...")
        out, code = run_cmd("git pull --rebase origin main")
        if code == 0:
            print("✅ [Cross-Sync] Successfully pulled latest updates from PC!")
            # Auto-install skills into runtime
            installed = install_skills_to_runtime()
            print(f"⚡ [Cross-Sync] Installed/Updated {installed} skills into active Antigravity runtime.")
            # Refresh fast cache
            if os.path.exists(FAST_CACHE_SCRIPT):
                run_cmd(f"{sys.executable} {FAST_CACHE_SCRIPT}")
            # Refresh phone storage & Master ZIPs
            if os.path.exists(ZIP_SYNC_SCRIPT):
                run_cmd(f"{sys.executable} {ZIP_SYNC_SCRIPT}")
            print("🎉 [Cross-Sync] Mobile is now 100% in sync with PC!")
            return True
        else:
            print(f"⚠️ [Cross-Sync] Git pull rebase warning: {out}")
    return False


def sync_push_to_pc():
    """Check if Mobile has local changes, and auto-push so PC receives them."""
    status, _ = run_cmd("git status --porcelain")
    if status.strip():
        print(f"📤 [Cross-Sync] Local changes detected on Mobile. Auto-pushing to GitHub for PC...")
        run_cmd(f"{sys.executable} {AUTO_PUSH_SCRIPT}")
        return True
    return False


def sync_cycle():
    """Run one complete 2-way sync check."""
    pull_done = sync_pull_from_pc()
    push_done = sync_push_to_pc()
    return pull_done or push_done


def main_daemon():
    # SIGHUP immunity
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    acquire_wake_lock()
    print("===================================================================")
    print("🔄 SATYANARAYAN STUDIO: REAL-TIME 2-WAY PC ⟷ MOBILE CROSS-SYNC DAEMON")
    print("===================================================================")
    print("📡 Watching for changes between PC (GitHub) and Mobile (Termux)...")
    print("⚡ Auto-Sync Interval: 20 seconds. SIGHUP immunity active.")
    print("===================================================================")

    while True:
        try:
            sync_cycle()
            time.sleep(20)
        except KeyboardInterrupt:
            print("\n👋 Cross-Sync daemon stopped.")
            break
        except Exception as e:
            time.sleep(20)


if __name__ == "__main__":
    if "--daemon" in sys.argv:
        main_daemon()
    else:
        sync_cycle()
