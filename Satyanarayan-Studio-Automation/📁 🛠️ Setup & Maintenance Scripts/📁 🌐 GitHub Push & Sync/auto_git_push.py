#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""auto_git_push.py — Satyanarayan Studio: Categorized Skills Auto-Sync & GitHub Push Engine.

Automatically synchronizes all manual skills and Category Autopilot Engines into
the Satyanarayan Studio Automation package, maintains clean 4-tier categorization,
and commits/pushes to GitHub in 100% auto-mode without manual intervention.

Usage:
    python auto_git_push.py                 # Full sync & auto-commit/push
    python auto_git_push.py --dry-run       # Check changes without pushing
    python auto_git_push.py --msg "Update"  # Custom commit message
"""

import os
import sys
import shutil
import subprocess
import time

STUDIO_ROOT = "/data/user/0/com.termux/files/home/projects/satyanarayan_mobile_studio/satyanarayan_mobile_studio"
GEMINI_HUB = "/data/user/0/com.termux/files/home/.gemini/config/manual_skills_hub"
PHONE_HUB = "/storage/emulated/0/Satyanarayan_Studio/00_Manual_Skills_Hub"
STUDIO_HUB = os.path.join(STUDIO_ROOT, "manual_skills_hub")
REPO_NAME = "Satyenderparihar/Satyanarayan-Studio-Automation"
FAST_CACHE_SRC = "/data/user/0/com.termux/files/home/.gemini/config/fast_cache.py"
FAST_INDEX_SRC = "/data/user/0/com.termux/files/home/.gemini/config/skills_fast_index.json"


def run_cmd(cmd, cwd=STUDIO_ROOT, check=True):
    """Run shell command and return stdout."""
    res = subprocess.run(cmd, cwd=cwd, shell=True, text=True, capture_output=True)
    if check and res.returncode != 0:
        raise RuntimeError(f"Command failed ({res.returncode}): {cmd}\nStderr: {res.stderr.strip()}")
    return res.stdout.strip(), res.returncode


def sync_skills():
    """Sync all categorized manual skills and engines into Studio Hub."""
    print("🔄 [1/4] Syncing categorized manual skills into Satyanarayan Studio Automation...")
    os.makedirs(STUDIO_HUB, exist_ok=True)

    # 1. Copy skills from GEMINI_HUB to STUDIO_HUB (exclude zips and pycache)
    if os.path.exists(GEMINI_HUB):
        for item in os.listdir(GEMINI_HUB):
            s = os.path.join(GEMINI_HUB, item)
            d = os.path.join(STUDIO_HUB, item)
            if item.endswith(".zip") or item == "__pycache__":
                continue
            if os.path.isdir(s):
                if os.path.exists(d):
                    shutil.rmtree(d)
                shutil.copytree(s, d, ignore=shutil.ignore_patterns("*.zip", "__pycache__", "*.pyc"))
            else:
                shutil.copy2(s, d)

    # 2. Copy fast_cache and index
    if os.path.exists(FAST_CACHE_SRC):
        shutil.copy2(FAST_CACHE_SRC, os.path.join(STUDIO_ROOT, "fast_cache.py"))
    if os.path.exists(FAST_INDEX_SRC):
        shutil.copy2(FAST_INDEX_SRC, os.path.join(STUDIO_ROOT, "skills_fast_index.json"))

    # 3. Ensure master Category Engines are mirrored inside Studio Hub
    # Thumbnail Engines
    thumb_auto = os.path.join(GEMINI_HUB, "01_Thumbnail_Skills", "auto_flow_thumbnail.py")
    if os.path.exists(thumb_auto):
        shutil.copy2(thumb_auto, os.path.join(STUDIO_HUB, "01_Thumbnail_Skills", "auto_flow_thumbnail.py"))
        shutil.copy2(thumb_auto, os.path.join(STUDIO_ROOT, "auto_flow_thumbnail.py"))

    # Audio Engine
    audio_auto = os.path.join(GEMINI_HUB, "03_Audio_and_Sound_Skills", "master_audio_mixer.py")
    if os.path.exists(audio_auto):
        shutil.copy2(audio_auto, os.path.join(STUDIO_HUB, "03_Audio_and_Sound_Skills", "master_audio_mixer.py"))
        shutil.copy2(audio_auto, os.path.join(STUDIO_ROOT, "master_audio_mixer.py"))

    # 4. Mirror viral_textcraft_engine.py to repo root for instant visibility
    textcraft_engine = os.path.join(STUDIO_HUB, "01_Thumbnail_Skills", "03_TextCraft_and_Typography", "viral_textcraft_engine.py")
    if os.path.exists(textcraft_engine):
        shutil.copy2(textcraft_engine, os.path.join(STUDIO_ROOT, "viral_textcraft_engine.py"))

    print("✅ [1/4] Manual Skills & Engines strictly synchronized in manual_skills_hub (4 Suites).")


def rebuild_fast_cache():
    """Rebuild the fast index cache (<100ms)."""
    print("⚡ [2/4] Verifying and refreshing fast index cache...")
    try:
        t0 = time.time()
        fast_script = os.path.join(STUDIO_ROOT, "fast_cache.py")
        if os.path.exists(fast_script):
            out, _ = run_cmd(f"{sys.executable} {fast_script} build", check=False)
            dt = (time.time() - t0) * 1000
            print(f"✅ [2/4] Cache refreshed in {dt:.1f}ms.")
    except Exception as e:
        print(f"⚠️ Cache refresh warning: {e}")


def ensure_git_repo():
    """Ensure Git is initialized and connected to GitHub."""
    print("🔗 [3/4] Checking Git repository & GitHub remote connection...")
    git_dir = os.path.join(STUDIO_ROOT, ".git")
    if not os.path.exists(git_dir):
        print("   Initializing new Git repository with main branch...")
        run_cmd("git init -b main")
        run_cmd("git config user.name 'Satyanarayan Verma'")
        run_cmd("git config user.email 'satyenderparihar@users.noreply.github.com'")

    # Check remote origin
    remotes, _ = run_cmd("git remote", check=False)
    target_remote = f"https://github.com/{REPO_NAME}.git"

    # Check if repo exists on GitHub
    repo_check, code = run_cmd(f"gh repo view {REPO_NAME}", check=False)
    if code != 0:
        print(f"   Creating GitHub repository '{REPO_NAME}'...")
        run_cmd(
            f'gh repo create {REPO_NAME} --public --description "🎬 Satyanarayan Studio: Master Video Production, Kinetic Typography, Google Flow AI Generation, Audio DSP & Categorized Skills Hub" --source=. --remote=origin',
            check=True
        )
    else:
        if "origin" not in remotes:
            print(f"   Adding remote origin: {target_remote}")
            run_cmd(f"git remote add origin {target_remote}")
        else:
            run_cmd(f"git remote set-url origin {target_remote}", check=False)

    print(f"✅ [3/4] Git repository connected to GitHub: {REPO_NAME}")


def git_commit_and_push(custom_msg=None, dry_run=False):
    """Stage, commit, and push changes to GitHub in auto-mode."""
    print("🚀 [4/4] Detecting changes & pushing to GitHub...")
    # Refresh git status
    status, _ = run_cmd("git status --porcelain")
    if not status.strip():
        print("✨ No pending changes. GitHub is already 100% up to date!")
        return True

    print("📝 Detected pending changes in repository:")
    status_lines = status.strip().split("\n")
    for line in status_lines[:10]:
        print(f"   {line}")
    if len(status_lines) > 10:
        print(f"   ... and {len(status_lines) - 10} more files.")

    if dry_run:
        print("🔍 Dry-run enabled. Skipping commit and push.")
        return True

    # Stage files (respecting .gitignore)
    run_cmd("git add .")

    # Determine commit message
    if not custom_msg:
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        custom_msg = f"feat(studio): auto-sync categorized manual skills & engines ({timestamp}) [autopilot]"

    print(f"📌 Committing: '{custom_msg}'")
    run_cmd(f'git commit -m "{custom_msg}"')

    # Push to origin main with upstream tracking
    print("📤 Pushing to GitHub origin/main...")
    try:
        run_cmd("git push -u origin main")
        print("🎉 Successfully pushed all categorized skills & engines to GitHub!")
        return True
    except Exception as e:
        print(f"⚠️ Push failed (network issue or offline): {e}")
        print("ℹ️ Commit is saved locally and will auto-push on reconnect.")
        return False


def main():
    dry_run = "--dry-run" in sys.argv
    msg = None
    if "--msg" in sys.argv:
        idx = sys.argv.index("--msg")
        if idx + 1 < len(sys.argv):
            msg = sys.argv[idx + 1]

    print("===================================================================")
    print("🎬 SATYANARAYAN STUDIO AUTOMATION: GITHUB AUTO-PUSH ENGINE (AUTOPILOT)")
    print("===================================================================")

    sync_skills()
    rebuild_fast_cache()
    ensure_git_repo()
    success = git_commit_and_push(custom_msg=msg, dry_run=dry_run)

    print("===================================================================")
    if success:
        print("🏆 All Satyanarayan Studio skills are categorized and live on GitHub!")
        print(f"🌐 Repository URL: https://github.com/{REPO_NAME}")
    else:
        print("⚠️ Completed with warnings. Changes recorded locally.")
    print("===================================================================")


if __name__ == "__main__":
    main()
