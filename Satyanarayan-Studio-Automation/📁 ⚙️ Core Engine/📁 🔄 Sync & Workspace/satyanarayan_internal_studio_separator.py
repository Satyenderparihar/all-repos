#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""satyanarayan_internal_studio_separator.py — Master Internal Studio Separator Engine.

Categorizes and organizes all loose files and scattered folders inside
D:\Antigravity - Agent\📁 🎬 Satyanarayan-Studio-Automation\ into 6 clean,
zero-numbered, emoji-first directories.

Enforces:
1. Rule 4: Strict Zero-Deletion Policy (Never delete, move safely to archive/destination).
2. Rule 5: Zero-Numbering Policy + Relevant Contextual Emojis.
3. Rule 11: Skill-First & Engine-First Factory Law.
4. Rule 12: Permanent Creator Identity Law.
"""

import os
import sys
import shutil

# Ensure UTF-8 output on Windows console
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

from pathlib import Path
for _p in Path(__file__).resolve().parents:
    if (_p / "studio.py").exists():
        STUDIO_ROOT = str(_p)
        break
else:
    STUDIO_ROOT = str(Path(__file__).resolve().parents[2])

# Target Categorized Directories (Rule 5: Zero Numbering + Contextual Emojis)
DIR_STYLE_REFS = os.path.join(STUDIO_ROOT, "📁 🎨 Style Reference Assets")
DIR_DOCS = os.path.join(STUDIO_ROOT, "📁 📚 Production Standards & Documentation")
DIR_ENGINES = os.path.join(STUDIO_ROOT, "📁 ⚡ Autonomous Studio Engines")
DIR_SCRIPTS = os.path.join(STUDIO_ROOT, "📁 🛠️ Setup & Maintenance Scripts")
DIR_ARCHIVES = os.path.join(STUDIO_ROOT, "📁 📦 Studio Archives & Backups")


def log(msg, status="✓"):
    print(f"[{status}] {msg}", flush=True)


def safe_move_or_merge(src, dst):
    """Safely move or merge file/directory without data loss."""
    if not os.path.exists(src):
        return False
    try:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.isdir(src):
            if os.path.exists(dst):
                # Merge directory contents
                for item in os.listdir(src):
                    s_item = os.path.join(src, item)
                    d_item = os.path.join(dst, item)
                    if os.path.exists(d_item):
                        continue
                    shutil.move(s_item, d_item)
                # Remove empty src directory only if completely empty
                try:
                    os.rmdir(src)
                except Exception:
                    pass
                log(f"Merged directory: '{os.path.basename(src)}' -> '{dst}'")
                return True
            else:
                shutil.move(src, dst)
                log(f"Moved directory: '{os.path.basename(src)}' -> '{dst}'")
                return True
        else:
            if os.path.exists(dst):
                import time
                suffix = int(time.time())
                base, ext = os.path.splitext(dst)
                dst = f"{base}_{suffix}{ext}"
            shutil.move(src, dst)
            log(f"Moved file: '{os.path.basename(src)}' -> '{dst}'")
            return True
    except Exception as e:
        log(f"Move failed for '{os.path.basename(src)}': {e}", status="⚠️")
        return False


def separate_style_references():
    """Group reference photos into 📁 🎨 Style Reference Assets."""
    os.makedirs(DIR_STYLE_REFS, exist_ok=True)

    # Search for all style reference folders (including trailing space variants)
    for entry in os.listdir(STUDIO_ROOT):
        full_p = os.path.join(STUDIO_ROOT, entry)
        if not os.path.isdir(full_p):
            continue

        clean_name = entry.strip().lower()
        if clean_name == "vox style":
            safe_move_or_merge(full_p, os.path.join(DIR_STYLE_REFS, "🎬 Vox Style Reference"))
        elif clean_name == "stick man style":
            safe_move_or_merge(full_p, os.path.join(DIR_STYLE_REFS, "✏️ Stickman Style Reference"))
        elif clean_name == "sticker style":
            safe_move_or_merge(full_p, os.path.join(DIR_STYLE_REFS, "🏷️ Sticker Style Reference"))


def separate_documentation():
    """Group production standards & playbooks into 📁 📚 Production Standards & Documentation."""
    os.makedirs(DIR_DOCS, exist_ok=True)

    docs_to_move = [
        "CRIME_DOCUMENTARY_STANDARD.md",
        "COMPULSORY_ASSET_DENSITY_STANDARD.md",
        "MASTER_PREMIUM_PRODUCTION_STANDARDS.md",
        "STYLE_REFERENCE_BIBLE.md",
        "ENGINE_V2.md",
        "PLAYBOOK.md",
        "SETUP.md",
        "MOBILE_GUIDE.md",
        "PC_MOBILE_SYNC_GUIDE.md",
        "START_HERE.txt",
    ]

    for doc in docs_to_move:
        src = os.path.join(STUDIO_ROOT, doc)
        dst = os.path.join(DIR_DOCS, doc)
        if os.path.exists(src):
            safe_move_or_merge(src, dst)

    # Core guidelines to mirror (keep in root for IDE/Agent hooks & also copy to docs for user browsing)
    core_guidelines = [
        "CREATIVE_DIRECTOR.md",
        "CHARACTER_MODE.md",
        "PERSISTENT_USER_RULES.md",
        "GEMINI.md",
        "AGENTS.md",
        "AGENT.md",
        "SKILL.md",
        "CLAUDE.md",
    ]
    for cg in core_guidelines:
        src = os.path.join(STUDIO_ROOT, cg)
        dst = os.path.join(DIR_DOCS, cg)
        if os.path.exists(src) and not os.path.exists(dst):
            try:
                shutil.copy2(src, dst)
                log(f"Mirrored guide: '{cg}' -> Docs folder")
            except Exception:
                pass


def separate_autonomous_engines():
    """Group specialized standalone engines into 📁 ⚡ Autonomous Studio Engines."""
    os.makedirs(DIR_ENGINES, exist_ok=True)

    # Create __init__.py so engines can be imported cleanly
    init_file = os.path.join(DIR_ENGINES, "__init__.py")
    if not os.path.exists(init_file):
        with open(init_file, "w", encoding="utf-8") as f:
            f.write("# Autonomous Studio Engines Package\n")

    engines_to_move = [
        "autonomous_youtube_autopilot_daemon.py",
        "auto_flow_thumbnail.py",
        "master_audio_mixer.py",
        "master_growth_engine.py",
        "thumbnail_trend_radar.py",
        "universal_engine_compiler.py",
        "universal_prompt_engine.py",
        "viral_textcraft_engine.py",
        "youtube_global_skills_radar.py",
        "youtube_universal_skills_engine.py",
        "cartesia_mcp.py",
        "fast_cache.py",
        "skills_fast_index.json",
        "youtube_skills_radar_cache.json",
    ]

    for eng in engines_to_move:
        src = os.path.join(STUDIO_ROOT, eng)
        dst = os.path.join(DIR_ENGINES, eng)
        if os.path.exists(src):
            safe_move_or_merge(src, dst)


def separate_maintenance_scripts():
    """Group shell scripts and git automation into 📁 🛠️ Setup & Maintenance Scripts."""
    os.makedirs(DIR_SCRIPTS, exist_ok=True)

    scripts_to_move = [
        "master_setup.sh",
        "setup_mobile.sh",
        "push_to_github.sh",
        "auto_git_push.py",
        "satyanarayan_pc_sync.sh",
        "make_shortcut.ps1",
        "create_shortcut.py",
        "chat_duration_tracker.py",
        "bidirectional_cross_sync.py",
    ]

    for sc in scripts_to_move:
        src = os.path.join(STUDIO_ROOT, sc)
        dst = os.path.join(DIR_SCRIPTS, sc)
        if os.path.exists(src):
            safe_move_or_merge(src, dst)


def separate_archives_and_scratches():
    """Safely archive scratch scripts, clones, and duplicate artifacts."""
    os.makedirs(DIR_ARCHIVES, exist_ok=True)

    items_to_archive = [
        "scratch_fix_selftest.py",
        "scratch_fix_studio.py",
        "portfolio_showcase_master.mp4",
        "portfolio_site",
        "2d-video-editing-studio",
        "claude video prompt builder",
        "claude video prompt builder.skill",
    ]

    for item in items_to_archive:
        src = os.path.join(STUDIO_ROOT, item)
        dst = os.path.join(DIR_ARCHIVES, item)
        if os.path.exists(src):
            safe_move_or_merge(src, dst)


def run_internal_separation():
    print("=" * 70, flush=True)
    print("🚀 SATYANARAYAN INTERNAL STUDIO SEPARATOR & FILE ARCHITECTURE", flush=True)
    print("=" * 70, flush=True)

    separate_style_references()
    separate_documentation()
    separate_autonomous_engines()
    separate_maintenance_scripts()
    separate_archives_and_scratches()

    print("=" * 70, flush=True)
    print("✅ INTERNAL STUDIO SEPARATION 100% COMPLETE & CLEAN!", flush=True)
    print("=" * 70, flush=True)


if __name__ == "__main__":
    run_internal_separation()
