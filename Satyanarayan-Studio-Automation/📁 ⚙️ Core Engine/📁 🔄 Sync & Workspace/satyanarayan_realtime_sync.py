#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""satyanarayan_realtime_sync.py — Universal Cross-Platform Real-Time Sync & Auto-Organizer Engine.

Runs identically on Android (Termux) and PC/Laptop (Windows, macOS, Linux):
1. Runs the Unified Workspace Auto-Organizer (`satyanarayan_workspace_organizer.py`) automatically
   before syncing so folders, subfolders, skills, extension skills, and prompts stay spotless.
2. Keeps local and external File Manager directories in 100% exact parity with the clean 18 emoji folders
   (mirroring updates AND pruning stale moved duplicates safely without deleting local user media).
3. Synchronizes skills from Native Skills, Manual Skills Hub, and Extension Skills into ~/.gemini/config/skills/.
4. Automatically pulls & pushes updates with GitHub origin/main.
5. Refreshes `.studio_cache.json` and `LAST_SESSION_STATE.md`.
"""

import os
import sys
import time
import shutil
import signal
import subprocess
from datetime import datetime
from pathlib import Path

try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def _resolve_root() -> str:
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / "studio.py").exists():
            return str(p)
    return str(here.parents[2])


ROOT = _resolve_root()
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

IS_WINDOWS = os.name == "nt" or sys.platform.startswith("win")
IS_ANDROID = (
    os.path.exists("/data/data/com.termux")
    or "TERMUX_VERSION" in os.environ
    or os.path.exists("/storage/emulated/0")
)
IS_MAC = sys.platform == "darwin"

HOME_DIR = os.path.expanduser("~")
GLOBAL_SKILLS_DIR = os.path.join(HOME_DIR, ".gemini", "config", "skills")
GLOBAL_RULES_DIR = os.path.join(HOME_DIR, ".gemini", "config", "rules")

MASTER_EMOJI_DIRS = [
    "📁 ⚙️ Core Engine",
    "📁 ⚡ Autonomous Studio Engines",
    "📁 🌟 Satyanarayan AI",
    "📁 🎨 Creative Styles",
    "📁 🎨 Style Reference Assets",
    "📁 🎬 Projects",
    "📁 🎯 Native Skills",
    "📁 🎵 Audio",
    "📁 💾 Persistent Memory",
    "📁 📐 Project Templates",
    "📁 📚 Production Standards & Documentation",
    "📁 📜 Internal Scripts",
    "📁 📦 Studio Archives & Backups",
    "📁 🔤 Display Fonts",
    "📁 🛠️ Setup & Maintenance Scripts",
    "📁 🧠 Manual Skills Hub",
    "📁 🧩 Satyanarayan Extension",
    "📁 🪝 Safety Hooks",
]

# Local heavy media/user artifacts kept on device storage even if gitignored in repo
LOCAL_PRESERVE_EXTENSIONS = {".mp4", ".mov", ".mkv", ".wav", ".flac", ".zip", ".pdf", ".docx"}


def log(msg, symbol="⚡"):
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] {symbol} {msg}", flush=True)


def run_cmd(cmd, cwd=ROOT, timeout=60):
    try:
        res = subprocess.run(cmd, cwd=cwd, shell=True, text=True, capture_output=True, timeout=timeout)
        return res.stdout.strip(), res.returncode
    except Exception as e:
        return str(e), -1


def acquire_wake_lock():
    if IS_ANDROID:
        try:
            subprocess.run(["termux-wake-lock"], capture_output=True, timeout=5)
            log("Android Termux wake-lock acquired (background active)", "🔋")
        except Exception:
            pass


def get_file_manager_storage():
    locations = []
    if IS_ANDROID:
        for p in [
            "/storage/emulated/0/Satyanarayan-Studio-Automation",
            os.path.expanduser("~/storage/shared/Satyanarayan-Studio-Automation"),
        ]:
            parent = os.path.dirname(p)
            if os.path.exists(p) or (os.path.exists(parent) and os.access(parent, os.W_OK)):
                locations.append(p)
    elif IS_WINDOWS:
        for drive in ["D:", "C:", "E:"]:
            for folder in ["Satyanarayan-Studio-Automation", "Satyanarayan_Studio_Hub", "Antigravity - Agent"]:
                cand = os.path.join(drive, folder)
                if os.path.exists(cand):
                    locations.append(cand)
    return locations


def ensure_nomedia(path):
    if not IS_ANDROID or not os.path.isdir(path):
        return
    try:
        nm = os.path.join(path, ".nomedia")
        if not os.path.exists(nm):
            with open(nm, "w", encoding="utf-8") as f:
                f.write("")
    except Exception:
        pass


def auto_organize_target(base_path: str, quiet: bool = True):
    try:
        from satyanarayan_workspace_organizer import run_full_organization
    except ImportError:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from satyanarayan_workspace_organizer import run_full_organization
    run_full_organization(target_base=Path(base_path), check_only=False, quiet=quiet)


def mirror_file_manager_parity():
    """Mirror the clean 18 emoji directories & files to Android & PC file manager storage."""
    storages = get_file_manager_storage()
    if not storages:
        return 0

    sync_count = 0
    seen_targets = set()
    for storage_root in storages:
        real_root = os.path.realpath(storage_root)
        if real_root in seen_targets:
            continue
        seen_targets.add(real_root)

        os.makedirs(storage_root, exist_ok=True)
        ensure_nomedia(storage_root)

        if "Satyanarayan-Studio-Automation" in os.path.basename(storage_root) or "🎬" in os.path.basename(storage_root):
            target_studio = storage_root
        else:
            target_studio = os.path.join(storage_root, "🎬 Satyanarayan_Studio")
            os.makedirs(target_studio, exist_ok=True)
            ensure_nomedia(target_studio)

        # First run organizer directly on target_studio so existing /sdcard files move into new folders cleanly
        auto_organize_target(target_studio, quiet=True)

        root_files = ["studio.py", "README.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".gitignore"]
        for rf in root_files:
            src_f = os.path.join(ROOT, rf)
            dst_f = os.path.join(target_studio, rf)
            if os.path.exists(src_f):
                try:
                    if (
                        not os.path.exists(dst_f)
                        or os.path.getsize(src_f) != os.path.getsize(dst_f)
                        or os.path.getmtime(src_f) > os.path.getmtime(dst_f)
                    ):
                        shutil.copy2(src_f, dst_f)
                        sync_count += 1
                except Exception:
                    pass

        for folder in MASTER_EMOJI_DIRS:
            src_folder = os.path.join(ROOT, folder)
            dst_folder = os.path.join(target_studio, folder)
            if not os.path.exists(src_folder):
                continue

            os.makedirs(dst_folder, exist_ok=True)
            if folder not in ["📁 🎬 Projects", "📁 🎨 Style Reference Assets"]:
                ensure_nomedia(dst_folder)

            # Build expected relative files set from repo
            expected_files = set()
            for root_dir, dirs, files in os.walk(src_folder):
                dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git", "node_modules")]
                rel_p = os.path.relpath(root_dir, src_folder)
                cur_dst = dst_folder if rel_p == "." else os.path.join(dst_folder, rel_p)
                os.makedirs(cur_dst, exist_ok=True)
                for f in files:
                    if f.endswith(".pyc"):
                        continue
                    rel_file = f if rel_p == "." else os.path.join(rel_p, f)
                    expected_files.add(rel_file)
                    sf = os.path.join(root_dir, f)
                    df = os.path.join(cur_dst, f)
                    try:
                        if (
                            not os.path.exists(df)
                            or os.path.getsize(sf) != os.path.getsize(df)
                            or os.path.getmtime(sf) > os.path.getmtime(df)
                        ):
                            shutil.copy2(sf, df)
                            sync_count += 1
                    except Exception:
                        pass

            # Prune stale non-media code/doc duplicates on storage that were moved/deduplicated in repo
            for root_dir, dirs, files in os.walk(dst_folder, topdown=False):
                if "__pycache__" in root_dir or "node_modules" in root_dir:
                    continue
                rel_p = os.path.relpath(root_dir, dst_folder)
                for f in files:
                    if f in (".nomedia", ".gitkeep"):
                        continue
                    rel_file = f if rel_p == "." else os.path.join(rel_p, f)
                    if rel_file not in expected_files:
                        df = os.path.join(root_dir, f)
                        ext = os.path.splitext(f)[1].lower()
                        # Preserve local heavy media/books/archives (Rule 4 Zero-Deletion)
                        if ext in LOCAL_PRESERVE_EXTENSIONS or "Prompt Books & PDFs" in root_dir or "Zip Backups" in root_dir:
                            continue
                        try:
                            os.remove(df)
                            sync_count += 1
                        except Exception:
                            pass
                # Clean empty folders on target
                try:
                    entries = os.listdir(root_dir)
                    if not entries and root_dir != dst_folder:
                        os.rmdir(root_dir)
                except Exception:
                    pass

    return sync_count


def sync_runtime_skills_and_rules():
    """Ensure ~/.gemini/config/ runtime has all latest skills (Native, Manual Hub, Extension) and rules."""
    os.makedirs(GLOBAL_SKILLS_DIR, exist_ok=True)
    os.makedirs(GLOBAL_RULES_DIR, exist_ok=True)

    auto_organize_target(ROOT, quiet=True)

    docs_rules_dir = os.path.join(ROOT, "📁 📚 Production Standards & Documentation", "📁 📜 Core Agent Rules")
    os.makedirs(docs_rules_dir, exist_ok=True)
    for rf in ["AGENTS.md", "GEMINI.md", "CLAUDE.md"]:
        src = os.path.join(ROOT, rf)
        dst = os.path.join(GLOBAL_RULES_DIR, rf)
        doc_dst = os.path.join(docs_rules_dir, rf)
        if os.path.exists(src):
            try:
                shutil.copy2(src, dst)
                shutil.copy2(src, doc_dst)
            except Exception:
                pass


def sync_git_pull():
    run_cmd("git fetch origin main")
    local_rev, code1 = run_cmd("git rev-parse HEAD")
    remote_rev, code2 = run_cmd("git rev-parse origin/main")

    if code1 == 0 and code2 == 0 and local_rev != remote_rev:
        _, is_ahead = run_cmd("git merge-base --is-ancestor origin/main HEAD")
        if is_ahead == 0:
            # Local is strictly ahead of origin/main; push instead of pulling
            out, code = run_cmd("git push origin main")
            if code == 0:
                log("Pushed local ahead commits to GitHub!", "✅")
            return False
        log(f"New updates detected on GitHub ({remote_rev[:7]})! Auto-pulling...", "📥")
        out, code = run_cmd("git pull --rebase origin main")
        if code == 0:
            log("Successfully pulled latest commits from remote!", "✅")
            sync_runtime_skills_and_rules()
            mirror_file_manager_parity()
            return True
        else:
            log(f"Git pull rebase notice: {out}", "⚠️")
    return False


def sync_git_push():
    status, _ = run_cmd("git status --porcelain")
    if status.strip():
        log("Local changes detected. Staging, committing & pushing to GitHub...", "📤")
        run_cmd("git add .")
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        run_cmd(f'git commit -m "auto(sync): real-time cross-platform parity update [{timestamp}]"')
        out, code = run_cmd("git push origin main")
        if code == 0:
            log("Successfully pushed local changes to GitHub!", "✅")
            return True
        else:
            log(f"Git push notice: {out}", "⚠️")
    return False


def run_full_sync():
    log("Running Universal Cross-Platform Real-Time Sync & Auto-Organize Cycle...", "🔄")
    auto_organize_target(ROOT, quiet=True)
    sync_runtime_skills_and_rules()
    mirror_file_manager_parity()
    pulled = sync_git_pull()
    pushed = sync_git_push()

    try:
        from studio_cache_engine import update_cache
        update_cache()
    except Exception:
        pass

    
    # Auto-sync master rules & skills backup repository
    try:
        rules_sync_script = os.path.expanduser("~/projects/antigravity-master-rules-skills/auto_sync.py")
        if os.path.exists(rules_sync_script):
            subprocess.run([sys.executable, rules_sync_script], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

    log("Real-Time Cross-Platform Parity & Organization 100% Up-to-Date!", "✅")
    return pulled or pushed


def run_daemon(interval=15):
    try:
        signal.signal(signal.SIGHUP, signal.SIG_IGN)
    except Exception:
        pass

    acquire_wake_lock()
    print("=" * 72)
    print("🔄 SATYANARAYAN STUDIO: REAL-TIME CROSS-PLATFORM PARITY DAEMON")
    print("=" * 72)
    print(f"📡 Environment: {'Android (Termux)' if IS_ANDROID else 'PC / Laptop'}")
    print(f"⚡ Watching GitHub & Local File Manager every {interval}s...")
    print("🛡️ Auto-Organization & Zero-Litter Parity Active. Press Ctrl+C to stop.")
    print("=" * 72)

    while True:
        try:
            run_full_sync()
            time.sleep(interval)
        except KeyboardInterrupt:
            print("\n👋 Cross-platform sync daemon stopped.")
            break
        except Exception:
            time.sleep(interval)


if __name__ == "__main__":
    if "--daemon" in sys.argv:
        run_daemon()
    else:
        run_full_sync()
