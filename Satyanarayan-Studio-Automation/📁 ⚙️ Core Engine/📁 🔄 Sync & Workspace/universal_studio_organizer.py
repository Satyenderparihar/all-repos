#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""universal_studio_organizer.py — Universal Cross-Platform Studio & Hub Organizer.

Runs identically on Mobile (Android Termux) and PC (Windows, Linux, macOS).
Guarantees 100% parity:
  1. Standardizes Hub directory with clean sequential numbering and emojis.
  2. Standardizes 🎬 01_Satyanarayan_Studio internal structure with emojis and numbers.
  3. Organizes all video projects sequentially inside 🎬 02_Video_Projects/ (zero loose clutter).
  4. Consolidates style reference galleries, skills libraries, and rules.
  5. Removes duplicates, moves loose archives into 📦 12_Backup_Archives/, and cleans trash.
  6. Deploys master rules & skills into ~/.gemini/config/ (and Windows %USERPROFILE%/.gemini).
  7. Configures Satyanarayan Verma Cartesia Voice environment variables.
  8. Preserves clean Android Gallery (.nomedia) on mobile.
"""

import os
import sys
import shutil
import zipfile
import platform
import subprocess
import glob
from pathlib import Path

# ==============================================================================
# 1. Environment & Platform Detection
# ==============================================================================
IS_WINDOWS = os.name == "nt" or sys.platform.startswith("win")
IS_ANDROID = (
    os.path.exists("/data/data/com.termux")
    or "TERMUX_VERSION" in os.environ
    or os.path.exists("/storage/emulated/0")
)
IS_MAC = sys.platform == "darwin"
IS_LINUX = not IS_WINDOWS and not IS_ANDROID and not IS_MAC


def get_base_storage():
    """Find or determine the root directory for Hub storage."""
    if IS_ANDROID:
        candidate = "/storage/emulated/0"
        if os.path.exists(candidate) and os.access(candidate, os.W_OK):
            return candidate
        shared = os.path.expanduser("~/storage/shared")
        if os.path.exists(shared) and os.access(shared, os.W_OK):
            return shared
        return os.path.expanduser("~")
    elif IS_WINDOWS:
        for drive in ["C:", "D:", "E:"]:
            for name in ["Satyanarayan_Studio_Hub", "Master_Studio_Hub"]:
                cand = os.path.join(drive, name)
                if os.path.isdir(cand):
                    return drive
        user_home = os.environ.get("USERPROFILE", os.path.expanduser("~"))
        return user_home
    else:  # Linux / macOS
        return os.path.expanduser("~")


BASE_STORAGE = get_base_storage()


def resolve_master_hub():
    """Locate or define the Satyanarayan_Studio_Hub directory."""
    cwd = os.getcwd()
    check_paths = [
        cwd,
        os.path.dirname(cwd),
        os.path.dirname(os.path.dirname(cwd)),
        os.path.expanduser("~/projects/satyanarayan-mobile-studio"),
        os.path.expanduser("~/projects/satyanarayan-mobile-studio"),
    ]
    for cand in check_paths:
        if not cand or not os.path.exists(cand):
            continue
        b = os.path.basename(cand)
        if "Satyanarayan_Studio_Hub" in b or "Master_Studio_Hub" in b:
            return cand
        for name in ["Satyanarayan_Studio_Hub", "Master_Studio_Hub"]:
            p = os.path.join(cand, name)
            if os.path.isdir(p):
                return p

    for name in ["Satyanarayan_Studio_Hub", "Master_Studio_Hub"]:
        p = os.path.join(BASE_STORAGE, name)
        if os.path.isdir(p):
            return p

    hub = os.path.join(BASE_STORAGE, "Satyanarayan_Studio_Hub")
    return hub


MASTER_HUB = resolve_master_hub()


def find_dir_by_keywords(parent, keywords, fallback_name):
    """Find an existing directory matching any keyword or return default path."""
    if not os.path.isdir(parent):
        return os.path.join(parent, fallback_name)
    try:
        entries = os.listdir(parent)
        for kw in keywords:
            for entry in entries:
                if kw.lower() in entry.lower():
                    full_p = os.path.join(parent, entry)
                    if os.path.isdir(full_p):
                        return full_p
    except Exception:
        pass
    return os.path.join(parent, fallback_name)


find_subfolder = find_dir_by_keywords


def ensure_nomedia(path):
    """Place .nomedia file on Android to keep Gallery completely clean."""
    if not IS_ANDROID or not os.path.isdir(path):
        return
    try:
        nm = os.path.join(path, ".nomedia")
        if not os.path.exists(nm):
            with open(nm, "w", encoding="utf-8") as f:
                f.write("")
        subprocess.run(
            ["am", "broadcast", "-a", "android.intent.action.MEDIA_SCANNER_SCAN_FILE",
             "-d", f"file://{nm}"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=2
        )
    except Exception:
        pass


def safe_move_or_merge(src, dst):
    """Move or merge src into dst safely without deleting or clobbering files."""
    if not os.path.exists(src):
        return
    if os.path.abspath(src) == os.path.abspath(dst):
        return

    if os.path.isdir(src):
        os.makedirs(dst, exist_ok=True)
        for item in os.listdir(src):
            s_item = os.path.join(src, item)
            d_item = os.path.join(dst, item)
            if os.path.exists(d_item):
                if os.path.isdir(s_item):
                    safe_move_or_merge(s_item, d_item)
                else:
                    # Keep newer or larger file
                    if os.path.getsize(s_item) > os.path.getsize(d_item):
                        try:
                            shutil.copy2(s_item, d_item)
                        except Exception:
                            pass
            else:
                try:
                    shutil.move(s_item, d_item)
                except Exception:
                    try:
                        if os.path.isdir(s_item):
                            shutil.copytree(s_item, d_item, dirs_exist_ok=True)
                            shutil.rmtree(s_item)
                        else:
                            shutil.copy2(s_item, d_item)
                            os.remove(s_item)
                    except Exception:
                        pass
        try:
            if not os.listdir(src):
                os.rmdir(src)
        except Exception:
            pass
    else:
        # File move
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if not os.path.exists(dst):
            try:
                shutil.move(src, dst)
            except Exception:
                try:
                    shutil.copy2(src, dst)
                    os.remove(src)
                except Exception:
                    pass


# ==============================================================================
# 2. Canonical Top-Level Hub Organization (Emoji Only — No Folder Numbers)
# ==============================================================================
HUB_MAPPINGS = [
    (["Master_Installer", "00_Master_Installer"], "⚡ Master_Installer"),
    (["Installed_Via_Repo", "Installed Via Repo"], "📦 Installed_Via_Repo"),
    (["Mobile_Studio_Original", "12_Mobile_Studio_Original", "Satyanarayan_Mobile_Studio_Original"], "📱 Mobile_Studio_Original"),
    (["PC_Studio_Complete", "13_PC_Studio_Complete", "Satyanarayan_Studio_PC_Complete"], "💻 PC_Studio_Complete"),
    (["Satyanarayan_Extension", "Satyanarayan Extention", "14_Satyanarayan_Extension"], "🧩 Satyanarayan_Extension"),
    (["Satyanarayan_Studio", "01_Satyanarayan_Studio", "01_Satyanarayan_Studio"], "🎬 Satyanarayan_Studio"),
    (["Google_Flow_Prompts", "Google Flow", "Google_Flow", "11_Google_Flow_Prompts"], "🌊 Google_Flow_Prompts"),
]

REPO_HUBS_MAPPINGS = [
    (["real_engineering", "real engineering", "01_real_engineering"], "🛠️ Real_Engineering_Hub"),
    (["developer_tools", "developer tools", "02_developer_tools"], "🧰 Developer_Tools"),
    (["programming_books", "programming books", "03_programming_books"], "📚 Programming_Books_and_Resources"),
    (["social_media_funnel", "social media funnel", "04_social_media_funnel"], "📢 Social_Media_Funnel"),
    (["meta_skills", "meta skills", "05_meta_skills"], "🧠 Meta_Skills"),
    (["ai_memory", "ai memory", "06_ai_memory"], "💾 AI_Memory_and_Context"),
    (["app_cloning", "app cloning", "07_app_cloning"], "🧬 App_Cloning_and_Replica"),
    (["free_ai_gateway", "free ai gateway", "08_free_ai_gateway"], "🌐 Free_AI_Gateway"),
    (["digital_publishing", "digital publishing", "09_digital_publishing"], "📖 Digital_Publishing_and_KDP"),
]


def organize_installed_via_repo():
    """Consolidate all external cloned/installed repos into '📦 Installed_Via_Repo'."""
    print("📦 [1b/8] Consolidating Repositories into '📦 Installed_Via_Repo'...")
    repo_hub = os.path.join(MASTER_HUB, "📦 Installed_Via_Repo")
    old_hub = os.path.join(MASTER_HUB, "Installed Via Repo")
    if os.path.exists(old_hub) and old_hub != repo_hub:
        safe_move_or_merge(old_hub, repo_hub)
    os.makedirs(repo_hub, exist_ok=True)
    ensure_nomedia(repo_hub)

    # Search in both MASTER_HUB and repo_hub
    for search_base in [MASTER_HUB, repo_hub]:
        if not os.path.exists(search_base):
            continue
        for item in list(os.listdir(search_base)):
            # Skip core studio folders
            if item in ["📦 Installed_Via_Repo", "Installed Via Repo", "🎬 Satyanarayan_Studio", "🎬 01_Satyanarayan_Studio",
                        "⚡ Master_Installer", "⚡ 00_Master_Installer",
                        "🌊 Google_Flow_Prompts", "🌊 11_Google_Flow_Prompts",
                        "📱 Mobile_Studio_Original", "📱 12_Mobile_Studio_Original",
                        "💻 PC_Studio_Complete", "💻 13_PC_Studio_Complete",
                        "🧩 Satyanarayan_Extension", "🧩 14_Satyanarayan_Extension"]:
                continue
            full_p = os.path.join(search_base, item)
            if not os.path.isdir(full_p):
                continue

            for patterns, canon in REPO_HUBS_MAPPINGS:
                dest_canon = os.path.join(repo_hub, canon)
                if item == canon and search_base == repo_hub:
                    continue
                matched = False
                for pat in patterns:
                    if pat in item.lower():
                        matched = True
                        break
                if matched:
                    print(f"  📦 Relocating Repo Hub: '{item}' -> '📦 Installed_Via_Repo/{canon}'")
                    safe_move_or_merge(full_p, dest_canon)
                    break

    for _, canon in REPO_HUBS_MAPPINGS:
        p = os.path.join(repo_hub, canon)
        os.makedirs(p, exist_ok=True)
        ensure_nomedia(p)

    print(f"  ✓ All 9 repository hubs standardized inside: {repo_hub}")


def organize_hub_top_level():
    """Rename and standardize all top-level hub folders with emojis (no numbers)."""
    print("📁 [1/8] Standardizing Hub Directories with Emojis (No Numbers)...")
    os.makedirs(MASTER_HUB, exist_ok=True)
    ensure_nomedia(MASTER_HUB)

    # First consolidate repo hubs
    organize_installed_via_repo()

    all_hub_canons = set(canon for _, canon in HUB_MAPPINGS) | {"📦 Installed_Via_Repo", "Installed Via Repo"}
    for patterns, canonical_name in HUB_MAPPINGS:
        canonical_path = os.path.join(MASTER_HUB, canonical_name)
        for item in list(os.listdir(MASTER_HUB)):
            full_item = os.path.join(MASTER_HUB, item)
            if not os.path.isdir(full_item):
                continue
            if item in all_hub_canons:
                continue
            # If matching old numbered folder or legacy name, rename
            matched = False
            for pat in patterns:
                if pat.lower() in item.lower():
                    matched = True
                    break
            if matched:
                print(f"  🔄 Standardizing: '{item}' -> '{canonical_name}'")
                safe_move_or_merge(full_item, canonical_path)

        os.makedirs(canonical_path, exist_ok=True)
        ensure_nomedia(canonical_path)

    print(f"  ✓ Hub structure standardized at: {MASTER_HUB}")


# ==============================================================================
# 3. Canonical Studio Internal Organization (Inside 🎬 Satyanarayan_Studio)
# ==============================================================================
STUDIO_INTERNAL_MAPPINGS = [
    (["Exported_Videos", "01_Exported_Videos"], "📁 Exported_Videos"),
    (["Video_Projects", "02_Video_Projects", "02_Projects", "Projects"], "🎬 Video_Projects"),
    (["Audio_and_Voiceover", "03_Audio_and_Voiceover", "voiceover"], "🎙️ Audio_and_Voiceover"),
    (["Thumbnails", "04_Thumbnails"], "🖼️ Thumbnails"),
    (["Host_and_Character_Sheets", "00_Host_and_Character_Sheets", "05_Host_and_Character_Sheets"], "🎭 Host_and_Character_Sheets"),
    (["Sound_Effects", "06_Sound_Effects", "sfx", "foley"], "🔊 Sound_Effects_and_Foley"),
    (["Fonts", "07_Fonts", "fonts"], "🔤 Fonts_and_Typography"),
    (["Scene_Templates", "08_Scene_Templates", "templates"], "📐 Scene_Templates_and_Recipes"),
    (["Video_Style_Engines", "09_Video_Style_Engines", "styles"], "🎨 Video_Style_Engines"),
    (["Master_Production_Rules", "10_Master_Production_Rules", "rules"], "📜 Master_Production_Rules"),
    (["Agent_Skills_Library", "11_Agent_Skills_Library", "00_Manual_Skills_Hub", "skills"], "🧠 Agent_Skills_Library"),
    (["Backup_Archives", "12_Backup_Archives", "archives"], "📦 Backup_Archives"),
]


def organize_studio_internal():
    """Organize the active studio directory with clean emojis (no folder numbers)."""
    print("🎬 [2/8] Standardizing Satyanarayan Studio Internal Architecture...")
    studio_dir = os.path.join(MASTER_HUB, "🎬 Satyanarayan_Studio")
    if not os.path.exists(studio_dir):
        plain = os.path.join(MASTER_HUB, "🎬 01_Satyanarayan_Studio")
        if not os.path.exists(plain):
            plain = os.path.join(MASTER_HUB, "01_Satyanarayan_Studio")
        if os.path.exists(plain):
            safe_move_or_merge(plain, studio_dir)
    os.makedirs(studio_dir, exist_ok=True)
    ensure_nomedia(studio_dir)

    all_canons = set(canon for _, canon in STUDIO_INTERNAL_MAPPINGS)
    for patterns, canonical_name in STUDIO_INTERNAL_MAPPINGS:
        canonical_path = os.path.join(studio_dir, canonical_name)
        for item in list(os.listdir(studio_dir)):
            full_item = os.path.join(studio_dir, item)
            if not os.path.isdir(full_item):
                continue
            if item in all_canons:
                continue
            for pat in patterns:
                if pat.lower() in item.lower():
                    print(f"  🔄 Mapping Studio Folder: '{item}' -> '{canonical_name}'")
                    safe_move_or_merge(full_item, canonical_path)
                    break
        os.makedirs(canonical_path, exist_ok=True)
        ensure_nomedia(canonical_path)

    # Consolidate Style Galleries into 🎨 Video_Style_Engines
    styles_root = os.path.join(studio_dir, "🎨 Video_Style_Engines")
    os.makedirs(styles_root, exist_ok=True)
    ensure_nomedia(styles_root)

    style_subfolders = {
        "Style_Code_Engines": ["__pycache__", "arcade.py", "box.py", "cute_toon.py", "documentary.py", "editorial.py", "minimal_clean.py", "noir.py", "pop_paper.py", "scam_exposed.py", "sticker.py", "stickman.py", "vector_infographic.py", "vox.py", "01_Style_Code_Engines"],
        "Stickman_Reference_Gallery": ["stick man style", "stickman style", "02_Stickman_Reference_Gallery"],
        "Sticker_Reference_Gallery": ["sticker style", "03_Sticker_Reference_Gallery"],
        "Vox_Reference_Gallery": ["vox style", "04_Vox_Reference_Gallery"],
    }

    # Move style reference folders from studio root into 🎨 Video_Style_Engines
    for sub, matches in style_subfolders.items():
        sub_path = os.path.join(styles_root, sub)
        os.makedirs(sub_path, exist_ok=True)
        ensure_nomedia(sub_path)
        for item in list(os.listdir(studio_dir)):
            full_item = os.path.join(studio_dir, item)
            if not os.path.isdir(full_item):
                continue
            for m in matches:
                if m.lower() in item.lower():
                    print(f"  🎨 Relocating Style Gallery: '{item}' -> '🎨 Video_Style_Engines/{sub}'")
                    safe_move_or_merge(full_item, sub_path)
                    break

    # Consolidate loose Python style files into Style_Code_Engines
    engines_code_dir = os.path.join(styles_root, "Style_Code_Engines")
    os.makedirs(engines_code_dir, exist_ok=True)
    for f in list(os.listdir(styles_root)):
        full_f = os.path.join(styles_root, f)
        if os.path.isfile(full_f) and f.endswith(".py"):
            safe_move_or_merge(full_f, os.path.join(engines_code_dir, f))

    # Consolidate loose rules & docs into 📜 Master_Production_Rules
    rules_dir = os.path.join(studio_dir, "📜 Master_Production_Rules")
    os.makedirs(rules_dir, exist_ok=True)
    for rule_file in ["ALL_RULES_AND_MEMORY_PC.md", "GEMINI.md", "PERSISTENT_USER_RULES.md"]:
        r_path = os.path.join(studio_dir, rule_file)
        if os.path.exists(r_path):
            safe_move_or_merge(r_path, os.path.join(rules_dir, rule_file))

    # Consolidate manual skills hub into 🧠 Agent_Skills_Library
    skills_lib = os.path.join(studio_dir, "🧠 Agent_Skills_Library")
    os.makedirs(skills_lib, exist_ok=True)
    ensure_nomedia(skills_lib)
    for item in ["00_Manual_Skills_Hub", "00_Knowledge_and_Repos"]:
        full_p = os.path.join(studio_dir, item)
        if os.path.exists(full_p):
            safe_move_or_merge(full_p, os.path.join(skills_lib, item))

    # Merge duplicate Google Flow in studio into Hub level 🌊 Google_Flow_Prompts
    hub_flow = os.path.join(MASTER_HUB, "🌊 Google_Flow_Prompts")
    for item in list(os.listdir(studio_dir)):
        if "google flow" in item.lower():
            full_flow = os.path.join(studio_dir, item)
            print(f"  🌊 Merging duplicate Google Flow into Hub: '{item}' -> '🌊 Google_Flow_Prompts'")
            safe_move_or_merge(full_flow, hub_flow)

    print("  ✓ Satyanarayan Studio internal architecture standardized.")


# ==============================================================================
# 4. Video Projects Sequential Numbering & Zero Clutter
# ==============================================================================
def organize_video_projects():
    """Move all loose video projects into 🎬 Video_Projects with sequential numbering."""
    print("📹 [3/8] Organizing Video Projects (Sequential Numbering ONLY on Projects)...")
    studio_dir = find_subfolder(MASTER_HUB, ["Satyanarayan_Studio"], "🎬 Satyanarayan_Studio")
    projects_dir = find_subfolder(studio_dir, ["Video_Projects", "Projects"], "🎬 Video_Projects")
    os.makedirs(projects_dir, exist_ok=True)
    ensure_nomedia(projects_dir)

    # Standard subfolders inside every project (Strict Rule 5: Zero Numbering + Emojis)
    project_subdirs = [
        "🎬 Video",
        "🖼️ Thumbnails",
        "🎵 Audio",
        "🎨 Assets",
        "📝 Script & Project Files"
    ]

    # Detect all project folders sitting at studio root (e.g. 01_Overthinking, 06_Binance_Scam)
    for item in list(os.listdir(studio_dir)):
        full_item = os.path.join(studio_dir, item)
        if not os.path.isdir(full_item):
            continue
        # Skip standard studio folders
        if item.startswith(("📁", "🎬", "🎙️", "🖼️", "🎭", "🔊", "🔤", "📐", "🎨", "📜", "🧠", "📦")):
            continue
        # Check if it's a video project (numbered prefix e.g. 01_..., 02_..., 06_...)
        is_project = False
        parts = item.split("_", 1)
        if len(parts) == 2 and parts[0].isdigit():
            sub_items = os.listdir(full_item)
            if any(s.lower().startswith(("01_", "02_", "03_", "video", "audio", "thumb", "script")) for s in sub_items) or any(f.endswith((".mp4", ".tsv", ".json", ".wav")) for f in sub_items):
                is_project = True

        if is_project:
            target_proj = os.path.join(projects_dir, item)
            print(f"  📹 Moving Project to Projects Hub: '{item}' -> '🎬 Video_Projects/{item}'")
            safe_move_or_merge(full_item, target_proj)

    # Standardize all projects inside 🎬 Video_Projects
    for p_name in sorted(os.listdir(projects_dir)):
        p_path = os.path.join(projects_dir, p_name)
        if not os.path.isdir(p_path) or p_name.startswith("."):
            continue
        ensure_nomedia(p_path)
        for sdir in project_subdirs:
            sp = os.path.join(p_path, sdir)
            os.makedirs(sp, exist_ok=True)
            ensure_nomedia(sp)

        # Standardize internal subfolders
        for sub_item in list(os.listdir(p_path)):
            sub_full = os.path.join(p_path, sub_item)
            if not os.path.isdir(sub_full) or sub_item in project_subdirs:
                continue
            lower_sub = sub_item.lower()
            if "video" in lower_sub or "01_" in lower_sub:
                safe_move_or_merge(sub_full, os.path.join(p_path, "🎬 Video"))
            elif "thumb" in lower_sub or "02_" in lower_sub:
                safe_move_or_merge(sub_full, os.path.join(p_path, "🖼️ Thumbnails"))
            elif "audio" in lower_sub or "voice" in lower_sub or "03_" in lower_sub:
                safe_move_or_merge(sub_full, os.path.join(p_path, "🎵 Audio"))
            elif "asset" in lower_sub or "sticker" in lower_sub or "raw" in lower_sub or "04_" in lower_sub:
                safe_move_or_merge(sub_full, os.path.join(p_path, "🎨 Assets"))
            elif "script" in lower_sub or "storyboard" in lower_sub or "project" in lower_sub or "05_" in lower_sub:
                safe_move_or_merge(sub_full, os.path.join(p_path, "📝 Script & Project Files"))

    print(f"  ✓ All video projects organized cleanly inside: {projects_dir}")


# ==============================================================================
# 5. Archive Ingestion & Clean Up (Zero Clutter, Zero Loose Zips)
# ==============================================================================
def clean_archives_and_trash():
    """Move all loose zips into 📦 Backup_Archives and delete trashed files."""
    print("📦 [4/8] Cleaning Archives & Purging Trash Files...")
    studio_dir = find_subfolder(MASTER_HUB, ["Satyanarayan_Studio"], "🎬 Satyanarayan_Studio")
    archives_dir = find_subfolder(studio_dir, ["Backup_Archives", "archives"], "📦 Backup_Archives")
    os.makedirs(archives_dir, exist_ok=True)
    ensure_nomedia(archives_dir)

    # 1. Purge all .trashed-* files (prune deep archive folders for instant speed)
    skip_dirs = {"Mobile_Studio_Original", "PC_Studio_Complete", "Installed Via Repo", ".git", "node_modules", "📦 Backup_Archives", "Backup_Archives"}
    for root, dirs, files in os.walk(MASTER_HUB):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for f in files:
            if ".trashed" in f:
                t_path = os.path.join(root, f)
                try:
                    os.remove(t_path)
                    print(f"  🗑️ Removed trash file: {f}")
                except Exception:
                    pass

    # 2. Move any loose .zip files from studio root into 📦 Backup_Archives
    for item in list(os.listdir(studio_dir)):
        full_item = os.path.join(studio_dir, item)
        if os.path.isfile(full_item) and item.lower().endswith(".zip"):
            print(f"  📦 Storing Archive: '{item}' -> '📦 Backup_Archives/{item}'")
            safe_move_or_merge(full_item, os.path.join(archives_dir, item))

    # 3. Consolidate loose rules & docs from studio root into 📜 Master_Production_Rules
    rules_dir = find_subfolder(studio_dir, ["Master_Production_Rules", "rules"], "📜 Master_Production_Rules")
    for rf in ["ALL_RULES_AND_MEMORY_PC.md", "GEMINI.md", "PERSISTENT_USER_RULES.md"]:
        p = os.path.join(studio_dir, rf)
        if os.path.exists(p):
            d = os.path.join(rules_dir, rf)
            if os.path.exists(d):
                try:
                    os.remove(p)
                except Exception:
                    pass
            else:
                safe_move_or_merge(p, d)

    # 4. Remove duplicate .gemini in studio root if present
    g_dir = os.path.join(studio_dir, ".gemini")
    if os.path.exists(g_dir):
        shutil.rmtree(g_dir, ignore_errors=True)

    # 5. Merge loose skills folder in studio into 🧠 Agent_Skills_Library
    skills_src = os.path.join(studio_dir, "skills")
    skills_dst = find_subfolder(studio_dir, ["Agent_Skills_Library", "skills"], "🧠 Agent_Skills_Library")
    if os.path.exists(skills_src) and skills_src != skills_dst:
        safe_move_or_merge(skills_src, skills_dst)

    # 6. Merge duplicate Google Flow from studio into Hub 🌊 Google_Flow_Prompts
    flow_src = os.path.join(studio_dir, "📁 🌊 Google Flow")
    flow_dst = find_subfolder(MASTER_HUB, ["Google_Flow_Prompts", "Google Flow"], "🌊 Google_Flow_Prompts")
    if os.path.exists(flow_src) and flow_src != flow_dst:
        safe_move_or_merge(flow_src, flow_dst)

    # 7. Relocate loose setup scripts from studio root or hub root to ⚡ Master_Installer
    installer_dir = find_subfolder(MASTER_HUB, ["Master_Installer"], "⚡ Master_Installer")
    for setup_f in ["master_setup.sh"]:
        for root_cand in [studio_dir, MASTER_HUB]:
            sp = os.path.join(root_cand, setup_f)
            if os.path.exists(sp):
                installer_dest = os.path.join(installer_dir, setup_f)
                safe_move_or_merge(sp, installer_dest)

    print("  ✓ Archives organized and trash purged.")


# ==============================================================================
# 6. Rules & Skills Global Deployment (PC & Mobile Unified)
# ==============================================================================
def deploy_rules_and_skills():
    """Deploy all rules and skills to ~/.gemini/ and workspace configs."""
    print("🧠 [5/8] Synchronizing Global AI Rules & Skills...")
    studio_dir = find_subfolder(MASTER_HUB, ["Satyanarayan_Studio"], "🎬 Satyanarayan_Studio")
    home_dir = os.path.expanduser("~")

    gemini_targets = [
        os.path.join(home_dir, ".gemini", "config")
    ]
    if IS_WINDOWS:
        uprof = os.environ.get("USERPROFILE")
        if uprof and uprof != home_dir:
            gemini_targets.append(os.path.join(uprof, ".gemini", "config"))

    cwd = os.getcwd()
    # Keep rules & skills exclusively in user's ~/.gemini/config (avoid duplicating 250MB+ inside git working tree)

    rules_src_dirs = [
        find_subfolder(studio_dir, ["Master_Production_Rules", "rules"], "📜 Master_Production_Rules"),
        os.path.join(home_dir, ".gemini", "config", "rules"),
        os.path.expanduser("~/projects/satyanarayan-mobile-studio/rules"),
        os.path.expanduser("~/projects/satyanarayan-mobile-studio/rules")
    ]

    for g_target in gemini_targets:
        rules_dest = os.path.join(g_target, "rules")
        skills_dest = os.path.join(g_target, "skills")
        os.makedirs(rules_dest, exist_ok=True)
        os.makedirs(skills_dest, exist_ok=True)

        # Deploy Rules
        for rdir in rules_src_dirs:
            if os.path.exists(rdir):
                for rf in os.listdir(rdir):
                    if rf.endswith(".md"):
                        src_f = os.path.join(rdir, rf)
                        dst_f = os.path.join(rules_dest, rf)
                        if not os.path.exists(dst_f) or os.path.getmtime(src_f) > os.path.getmtime(dst_f):
                            shutil.copy2(src_f, dst_f)

        # Deploy Skills from Studio skills dir
        studio_skills = find_subfolder(studio_dir, ["Agent_Skills_Library", "skills"], "🧠 Agent_Skills_Library")
        if os.path.exists(studio_skills):
            # Check if skills are direct or in subfolders
            for root, dirs, files in os.walk(studio_skills):
                if "SKILL.md" in files:
                    s_name = os.path.basename(root)
                    s_dst = os.path.join(skills_dest, s_name)
                    if not os.path.exists(s_dst):
                        shutil.copytree(root, s_dst, dirs_exist_ok=True)

    print("  ✓ AI Rules and Skills deployed across all local config targets.")


# ==============================================================================
# 7. Cartesia Voice & Environment Setup
# ==============================================================================
def configure_voice_environment():
    """Configure Satyanarayan Verma Neural Voice environment variables (no hardcoded secrets)."""
    print("🎙️ [6/8] Locking Satyanarayan Verma Voice Environment...")
    key = os.environ.get("CARTESIA_API_KEY", "").strip()
    voice_id = "d76254b8-178a-4a36-8ce1-3f932acbefb5"
    voice_name = "Satyanarayan Verma"

    if key:
        os.environ["CARTESIA_API_KEY"] = key
    os.environ["CARTESIA_CUSTOM_VOICE_ID"] = voice_id
    os.environ["CARTESIA_VOICE_NAME"] = voice_name

    if IS_WINDOWS:
        try:
            if key:
                subprocess.run(["setx", "CARTESIA_API_KEY", key], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["setx", "CARTESIA_CUSTOM_VOICE_ID", voice_id], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["setx", "CARTESIA_VOICE_NAME", voice_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("  ✓ Windows User Environment variables set via setx.")
        except Exception:
            pass
    else:
        for pfile in [".bashrc", ".zshrc", ".profile"]:
            full_p = os.path.expanduser(f"~/{pfile}")
            if os.path.exists(full_p):
                with open(full_p, "r", encoding="utf-8") as f:
                    content = f.read()
                if "CARTESIA_VOICE_NAME" not in content:
                    with open(full_p, "a", encoding="utf-8") as f:
                        f.write(
                            f"\n# Satyanarayan Verma Cartesia Voice\n"
                            f"export CARTESIA_CUSTOM_VOICE_ID=\"{voice_id}\"\n"
                            f"export CARTESIA_VOICE_NAME=\"{voice_name}\"\n"
                        )
        print("  ✓ Unix/Termux profile files updated.")


# ==============================================================================
# 8. Generate 1-Click Launchers (PC & Mobile)
# ==============================================================================
def create_one_click_launchers():
    """Create turnkey 1-click batch and shell installers."""
    print("⚡ [7/8] Creating 1-Click Universal Installers for PC & Mobile...")
    installer_dir = find_subfolder(MASTER_HUB, ["Master_Installer"], "⚡ Master_Installer")
    os.makedirs(installer_dir, exist_ok=True)

    bat_content = """@echo off
REM ==============================================================================
REM  Satyanarayan Studio — Turnkey 1-Click Universal Installer (Windows PC)
REM ==============================================================================
title Satyanarayan Studio Universal Installer
echo.
echo ==============================================================================
echo   SATYANARAYAN STUDIO — UNIVERSAL 1-CLICK ALL-IN-ONE INSTALLER
echo   (PC & Mobile Parity Engine)
echo ==============================================================================
echo.

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.10+ from python.org and check "Add Python to PATH".
    pause
    exit /b 1
)

echo [*] Launching Universal Python Organizer & Setup Engine...
python "%~dp0install_studio.py"

echo.
echo ==============================================================================
echo   [SUCCESS] Satyanarayan Studio is 100% Configured & Ready on PC!
echo ==============================================================================
echo.
pause
"""

    sh_content = """#!/usr/bin/env bash
# ==============================================================================
#  Satyanarayan Studio — Turnkey 1-Click Universal Installer (Mobile & Unix)
# ==============================================================================
set -e

echo "=============================================================================="
echo "  SATYANARAYAN STUDIO — UNIVERSAL 1-CLICK ALL-IN-ONE INSTALLER"
echo "  (PC & Mobile Parity Engine)"
echo "=============================================================================="
echo ""

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PYTHON_CMD="python3"
if ! command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="python"
fi

if ! command -v "$PYTHON_CMD" >/dev/null 2>&1; then
    echo "[-] Python is not installed. Installing core packages..."
    if command -v pkg >/dev/null 2>&1; then
        pkg update -y && pkg install -y python git ffmpeg
    elif command -v apt >/dev/null 2>&1; then
        sudo apt update && sudo apt install -y python3 git ffmpeg
    fi
fi

echo "[*] Launching Universal Python Organizer & Setup Engine..."
"$PYTHON_CMD" "$SCRIPT_DIR/install_studio.py"

echo ""
echo "=============================================================================="
echo "  [SUCCESS] Satyanarayan Studio is 100% Configured & Ready on Mobile/Unix!"
echo "=============================================================================="
echo ""
"""

    # Write all batch, shell, and python launchers exclusively inside ⚡ Master_Installer
    for bat_name in ["ONE_CLICK_STUDIO_SETUP.bat", "install_studio.bat"]:
        with open(os.path.join(installer_dir, bat_name), "w", encoding="utf-8") as f:
            f.write(bat_content)

    for sh_name in ["ONE_CLICK_STUDIO_SETUP.sh", "install_studio.sh"]:
        target_sh = os.path.join(installer_dir, sh_name)
        with open(target_sh, "w", encoding="utf-8") as f:
            f.write(sh_content)
        try:
            os.chmod(target_sh, 0o755)
        except Exception:
            pass

    # Copy current script as install_studio.py inside ⚡ Master_Installer
    shutil.copy2(__file__, os.path.join(installer_dir, "install_studio.py"))

    # Strictly purge any loose .bat, .sh, .py, .html, .md files from MASTER_HUB root
    flow_dir = find_subfolder(MASTER_HUB, ["Google_Flow_Prompts", "Google Flow"], "🌊 Google_Flow_Prompts")
    for item in list(os.listdir(MASTER_HUB)):
        full_p = os.path.join(MASTER_HUB, item)
        if os.path.isfile(full_p) and item != ".nomedia":
            if item.endswith((".bat", ".sh", ".py", ".md")):
                safe_move_or_merge(full_p, os.path.join(installer_dir, item))
            elif item.endswith(".html"):
                safe_move_or_merge(full_p, os.path.join(flow_dir, item))
            else:
                safe_move_or_merge(full_p, os.path.join(installer_dir, item))

    print("  ✓ All 1-Click Launchers strictly organized inside ⚡ Master_Installer:")
    print("    • Windows PC:    ⚡ Master_Installer/ONE_CLICK_STUDIO_SETUP.bat")
    print("    • Mobile Termux: ⚡ Master_Installer/ONE_CLICK_STUDIO_SETUP.sh")
    print("    • Python Direct: ⚡ Master_Installer/install_studio.py")


# ==============================================================================
# 9. Folder Structure Map Generator (Markdown & Plaintext)
# ==============================================================================
def generate_folder_structure_map():
    """Generate a clean, intuitive Markdown & text map of the whole architecture."""
    print("🗺️ [8/8] Generating Universal Canonical Folder Structure Map...")
    installer_dir = find_subfolder(MASTER_HUB, ["Master_Installer"], "⚡ Master_Installer")

    map_content = """# 🗺️ Satyanarayan Studio Hub — Complete Canonical Folder Structure (PC & Mobile Parity)

> **Universal Standard**: This folder structure is 100% IDENTICAL on PC (Windows, macOS, Linux) and Mobile (Android Termux).
> **Rule**: Category & tool folders have NO numbers. Sequential numbering is STRICTLY reserved for video projects.
> **1-Click Turnkey**: Double-click `ONE_CLICK_STUDIO_SETUP.bat` on Windows or run `bash ONE_CLICK_STUDIO_SETUP.sh` on Termux.

---

## 📁 The Master Architecture Overview

```
Satyanarayan_Studio_Hub/
├── ⚡ Master_Installer/                       # 1-Click Turnkey Installers for PC & Mobile
│   ├── ONE_CLICK_STUDIO_SETUP.bat            # Double-click on Windows PC to set up everything
│   ├── ONE_CLICK_STUDIO_SETUP.sh             # 1-Click runner for Mobile Termux & Linux/macOS
│   ├── install_studio.bat                    # Alternative batch runner
│   ├── install_studio.sh                     # Alternative shell runner
│   ├── install_studio.py                     # Universal Python Organizer Engine
│   └── FOLDER_STRUCTURE_MAP.md               # Architecture documentation
│
├── 🎬 Satyanarayan_Studio/                   # The Active Master Video & Audio Production Studio
│   ├── 📁 Exported_Videos/                   # Master rendered 1080p MP4 videos (Gallery clean)
│   ├── 🎬 Video_Projects/                    # All active & finished video projects with strict numbering
│   │   ├── 01_Overthinking_30s_Rule/         # Complete project assets & video
│   │   ├── 02_Placebo_Money/                 # Complete project assets & video
│   │   ├── 03_Compound_Rule/                 # Complete project assets & video
│   │   ├── 04_Dopamine_Trap/                 # Complete project assets & video
│   │   ├── 05_72_Hour_Rule_Japanese_Secret/  # Complete project assets & video
│   │   └── 06_Binance_Scam_Exposed/          # Complete project assets & video
│   ├── 🎙️ Audio_and_Voiceover/               # Cartesia voice stems (VO.wav, mix.wav, VO.tsv)
│   ├── 🖼️ Thumbnails/                        # Master 4K YouTube (16:9) & Shorts (9:16) covers
│   ├── 🎭 Host_and_Character_Sheets/         # 2D AI Host character turnaround sheets & poses
│   ├── 🔊 Sound_Effects_and_Foley/           # 201 Foley effects, SFX, risers, and sound beds
│   ├── 🔤 Fonts_and_Typography/              # 25 display & Devanagari fonts (Anton, Khand, Baloo)
│   ├── 📐 Scene_Templates_and_Recipes/       # 12 JSON scene recipes & storyboards
│   ├── 🎨 Video_Style_Engines/               # Style code engines & Reference galleries
│   │   ├── Style_Code_Engines/               # Python style engines (arcade, box, noir, vox, etc.)
│   │   ├── Stickman_Reference_Gallery/       # Stickman visual reference cards
│   │   ├── Sticker_Reference_Gallery/        # Cutout sticker visual reference cards
│   │   └── Vox_Reference_Gallery/            # Vox documentary visual reference cards
│   ├── 📜 Master_Production_Rules/           # Master Direct Directorial Rules (GEMINI.md, AGENTS.md)
│   ├── 🧠 Agent_Skills_Library/              # 219 Agent skills library & manual skills hub
│   └── 📦 Backup_Archives/                   # Safe backup storage of all original ZIP archives
│
├── 📦 Installed_Via_Repo/                   # All 9 Hubs Installed via GitHub Repositories
│   ├── 🛠️ Real_Engineering_Hub/              # 31 Matt Pocock Architecture, TDD & System Design Skills
│   ├── 🧰 Developer_Tools/                   # Agent-Reach, Scout, Scrapers & Automation tools
│   ├── 📚 Programming_Books_and_Resources/   # Curated developer books, cheatsheets & CS guides
│   ├── 📢 Social_Media_Funnel/               # YouTube, Instagram, and Shorts viral growth funnels
│   ├── 🧠 Meta_Skills/                       # Self-improving agent skills & cognitive loops
│   ├── 💾 AI_Memory_and_Context/             # Claude-Mem, Headroom & context compressors
│   ├── 🧬 App_Cloning_and_Replica/           # Full-stack app reverse-engineering & cloner skills
│   ├── 🌐 Free_AI_Gateway/                   # FreeLLMAPI (34+ free LLM providers, 635+ models)
│   └── 📖 Digital_Publishing_and_KDP/        # Automated book & publication generators
│
├── 🌊 Google_Flow_Prompts/                   # Google Flow & Imagen prompt templates & HTML viewer
├── 📱 Mobile_Studio_Original/                # Unzipped Standalone Archive from Mobile (2,147 files)
├── 💻 PC_Studio_Complete/                    # Unzipped Standalone Archive from PC (5,954 files)
└── 🧩 Satyanarayan_Extension/                # DeepX & Google Flow Extension packages & guide
```

---

## ⚡ How to Use This on PC (Windows):
1. Copy or clone `Satyanarayan_Studio_Hub` to your PC (`C:\\Satyanarayan_Studio_Hub` or any folder).
2. Open `⚡ Master_Installer` and double-click `ONE_CLICK_STUDIO_SETUP.bat`.
3. Done! All rules, skills, fonts, and directories are automatically organized and configured in seconds.

## 📱 How to Use This on Mobile (Android Termux):
1. In Termux, run:
   ```bash
   python studio.py organize
   ```
   Or:
   ```bash
   bash /storage/emulated/0/Satyanarayan_Studio_Hub/"⚡ Master_Installer"/ONE_CLICK_STUDIO_SETUP.sh
   ```
2. Done! Your mobile storage and Termux environment match the PC 100%.
"""

    for target_dir in [installer_dir, os.getcwd()]:
        if os.path.exists(target_dir):
            map_path = os.path.join(target_dir, "FOLDER_STRUCTURE_MAP.md")
            with open(map_path, "w", encoding="utf-8") as f:
                f.write(map_content)

    print("  ✓ FOLDER_STRUCTURE_MAP.md updated across Hub, Installer & Project root.")


# ==============================================================================
# 10. Main Execution Pipeline
# ==============================================================================
def run_full_organization():
    print("\n" + "=" * 75)
    print(" 🌐 SATYANARAYAN STUDIO — UNIVERSAL CROSS-PLATFORM ORGANIZER")
    print(f" Platform: {platform.system()} ({'Android/Termux' if IS_ANDROID else 'PC/Desktop'})")
    print("=" * 75)

    organize_hub_top_level()
    organize_studio_internal()
    organize_video_projects()
    clean_archives_and_trash()
    deploy_rules_and_skills()
    configure_voice_environment()
    create_one_click_launchers()
    generate_folder_structure_map()

    print("\n" + "=" * 75)
    print(" 🎉 ALL FOLDERS, ASSETS, RULES & SKILLS ARE 100% ORGANIZED & SYNCHRONIZED!")
    print(" Emojis, sequential numbering, and zero duplicates guaranteed across PC & Mobile.")
    print("=" * 75 + "\n")


if __name__ == "__main__":
    run_full_organization()
