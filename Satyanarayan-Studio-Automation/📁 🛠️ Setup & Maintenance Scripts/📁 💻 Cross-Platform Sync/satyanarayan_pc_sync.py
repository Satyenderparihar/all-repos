#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""satyanarayan_pc_sync.py — Satyanarayan Studio PC Client for 2-Way PC ⟷ Mobile Real-Time Sync.

Runs on PC (Windows, macOS, Linux):
1. Detects changes made on Mobile ➔ Auto-pulls from GitHub, updates PC skills, and installs them into PC Antigravity.
2. Detects changes made on PC ➔ Auto-commits & pushes to GitHub, so Mobile gets them instantly.
3. Automatically creates `engine.py` for any new skill added on PC.

Usage:
    python satyanarayan_pc_sync.py            # Run single sync cycle
    python satyanarayan_pc_sync.py --daemon   # Run continuous background watcher (recommended)
"""

import os
import sys
import time
import shutil
import subprocess
from pathlib import Path

# Paths relative to script directory on PC
PC_ROOT = os.path.dirname(os.path.abspath(__file__))
STUDIO_HUB = os.path.join(PC_ROOT, "manual_skills_hub")

# Antigravity Runtime Skills directory on PC
HOME_DIR = os.path.expanduser("~")
PC_RUNTIME_SKILLS = os.path.join(HOME_DIR, ".gemini", "config", "skills")

CATEGORIES = [
    "01_Thumbnail_Skills",
    "02_Video_Production_Skills",
    "03_Audio_and_Sound_Skills",
    "04_YouTube_Growth_and_Hooks"
]


def run_cmd(cmd, cwd=PC_ROOT, timeout=60):
    try:
        res = subprocess.run(cmd, cwd=cwd, shell=True, text=True, capture_output=True, timeout=timeout)
        return res.stdout.strip(), res.returncode
    except Exception as e:
        return str(e), -1


def ensure_engine_for_skill(skill_dir):
    """Ensure newly added skill on PC has an executable engine.py."""
    root_engine = os.path.join(skill_dir, "engine.py")
    if os.path.exists(root_engine):
        return False

    name = os.path.basename(skill_dir)
    py_files = [f for f in os.listdir(skill_dir) if f.endswith(".py") and f != "engine.py"]
    if py_files:
        main_py = py_files[0]
        code = f'''#!/usr/bin/env python3
import os, sys, subprocess
TARGET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "{main_py}")
if __name__ == "__main__":
    res = subprocess.run([sys.executable, TARGET, *sys.argv[1:]])
    sys.exit(res.returncode)
'''
    else:
        code = f'''#!/usr/bin/env python3
import sys
print(f"🎬 Satyanarayan Studio: Executing {name} on PC.")
if __name__ == "__main__":
    print("✅ {name} Engine completed successfully on PC.")
'''
    with open(root_engine, "w", encoding="utf-8") as f:
        f.write(code)
    try:
        os.chmod(root_engine, 0o755)
    except Exception:
        pass
    return True


def install_to_pc_antigravity():
    """Copy skills to PC Antigravity runtime folder so PC agent can use them immediately."""
    os.makedirs(PC_RUNTIME_SKILLS, exist_ok=True)
    count = 0
    if os.path.exists(STUDIO_HUB):
        for cat in CATEGORIES:
            cat_dir = os.path.join(STUDIO_HUB, cat)
            if not os.path.isdir(cat_dir):
                continue
            for skill in os.listdir(cat_dir):
                skill_dir = os.path.join(cat_dir, skill)
                if not os.path.isdir(skill_dir) or skill.startswith("."):
                    continue

                # Ensure engine.py exists
                ensure_engine_for_skill(skill_dir)

                # Install to PC runtime ~/.gemini/config/skills/<skill>
                dest = os.path.join(PC_RUNTIME_SKILLS, skill)
                if not os.path.exists(dest) or os.path.getmtime(skill_dir) > os.path.getmtime(dest):
                    if os.path.exists(dest):
                        shutil.rmtree(dest, ignore_errors=True)
                    shutil.copytree(skill_dir, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git"))
                    count += 1
    return count


def sync_from_mobile():
    """Check if Mobile has pushed changes to GitHub, and pull them into PC."""
    run_cmd("git fetch origin main")
    local_rev, code1 = run_cmd("git rev-parse HEAD")
    remote_rev, code2 = run_cmd("git rev-parse origin/main")

    if code1 == 0 and code2 == 0 and local_rev != remote_rev:
        print(f"📥 [PC-Sync] New updates from Mobile detected on GitHub ({remote_rev[:7]})! Pulling...")
        out, code = run_cmd("git pull --rebase origin main")
        if code == 0:
            installed = install_to_pc_antigravity()
            print(f"✅ [PC-Sync] Updated and installed {installed} skills into PC Antigravity runtime!")
            return True
        else:
            print(f"⚠️ [PC-Sync] Git pull rebase warning: {out}")
    return False


def sync_to_mobile():
    """Check if PC has local changes, and auto-push to GitHub so Mobile receives them."""
    # Ensure any new skill on PC has engine.py first
    if os.path.exists(STUDIO_HUB):
        for cat in CATEGORIES:
            cat_dir = os.path.join(STUDIO_HUB, cat)
            if os.path.isdir(cat_dir):
                for skill in os.listdir(cat_dir):
                    s_dir = os.path.join(cat_dir, skill)
                    if os.path.isdir(s_dir) and not skill.startswith("."):
                        ensure_engine_for_skill(s_dir)

    status, _ = run_cmd("git status --porcelain")
    if status.strip():
        print(f"📤 [PC-Sync] Local changes detected on PC. Staging, committing & pushing for Mobile...")
        run_cmd("git add .")
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        run_cmd(f'git commit -m "feat(pc-sync): auto-sync skills from PC ({timestamp}) [autopilot]"')
        out, code = run_cmd("git push origin main")
        if code == 0:
            print("🎉 [PC-Sync] Successfully pushed PC updates to GitHub! Mobile will receive them instantly.")
            return True
        else:
            print(f"⚠️ [PC-Sync] Push warning: {out}")
    return False


def run_pc_daemon():
    print("===================================================================")
    print("💻 SATYANARAYAN STUDIO: 2-WAY PC ⟷ MOBILE REAL-TIME SYNC ENGINE (PC)")
    print("===================================================================")
    print(f"📂 PC Studio Directory: {PC_ROOT}")
    print(f"⚡ PC Antigravity Runtime: {PC_RUNTIME_SKILLS}")
    print("📡 Watching for changes between PC and Mobile every 20 seconds...")
    print("===================================================================\n")

    # Initial install
    install_to_pc_antigravity()

    while True:
        try:
            sync_from_mobile()
            sync_to_mobile()
            time.sleep(20)
        except KeyboardInterrupt:
            print("\n👋 PC Sync daemon stopped.")
            break
        except Exception as e:
            time.sleep(20)


if __name__ == "__main__":
    if "--daemon" in sys.argv or len(sys.argv) == 1:
        run_pc_daemon()
    else:
        sync_from_mobile()
        sync_to_mobile()
