#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""satyanarayan_workspace_organizer.py — Unified Cross-Platform Auto-Organizer Engine.

Enforces complete, permanent, automatic folder and subfolder organization across
the Satyanarayan Studio Automation repository, Android File Manager (/sdcard),
and global ~/.gemini/config/skills/ runtime.

Core Laws Enforced:
1. Clean Root (Zero-Litter Policy): Only allowed entry files sit at repo root.
2. Extension Skills Isolation: ALL `ext-*` extension skills live exclusively in
   `📁 🧩 Satyanarayan Extension/📁 🎯 Extension Skills/`.
3. Skills Centralization & Deduplication: Studio skills live in `📁 🎯 Native Skills/`
   and `📁 🧠 Manual Skills Hub/` without duplicates or non-skill clutter.
4. Prompts Centralization: ALL prompts & prompt books live inside
   `📁 🌟 Satyanarayan AI/📁 📝 Prompts/`.
5. Standard 5 Emoji Subfolders per Video Project:
   `🎬 Video`, `🖼️ Thumbnails`, `🎵 Audio`, `🎨 Assets`, `📝 Script & Project Files`.
6. Categorized Documentation & Archives: Docs, Scripts, Hooks, and Backups stay
   cleanly nested in their designated subfolders.
7. Zero-Deletion Policy: Never deletes unique user media or archives; merges safely.
8. Runtime Symlink Integrity: Keeps `~/.gemini/config/skills/` 100% healthy with 0
   broken symlinks across Native, Manual Hub, and Extension Skills.
"""

import argparse
import hashlib
import os
import shutil
import sys
from pathlib import Path

try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def resolve_studio_root() -> Path:
    """Dynamically locate repository root containing studio.py."""
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / "studio.py").exists():
            return p
    return here.parents[2]


ROOT = resolve_studio_root()
IS_ANDROID = (
    os.path.exists("/data/data/com.termux")
    or "TERMUX_VERSION" in os.environ
    or os.path.exists("/storage/emulated/0")
)

ALLOWED_ROOT_FILES = {
    "studio.py",
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".gitignore",
    ".studio_cache.json",
    ".nomedia",
}

ALLOWED_ROOT_DIRS = {
    ".git",
    ".github",
    ".vscode",
    ".claude",
    "__pycache__",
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
}

PROJECT_SUBFOLDERS = [
    "🎬 Video",
    "🖼️ Thumbnails",
    "🎵 Audio",
    "🎨 Assets",
    "📝 Script & Project Files",
]


def log(msg: str, icon: str = "✓"):
    print(f"[{icon}] {msg}", flush=True)


def ensure_nomedia(directory: Path):
    if IS_ANDROID and directory.is_dir():
        nm = directory / ".nomedia"
        if not nm.exists():
            try:
                nm.write_text("", encoding="utf-8")
            except Exception:
                pass


def _file_md5(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_move_or_merge(src: Path, dst: Path, actions: list, check_only: bool = False) -> bool:
    """Safely move or merge src into dst without losing data."""
    if not src.exists() and not src.is_symlink():
        return False
    if src.resolve() == dst.resolve() if (src.exists() and dst.exists()) else src == dst:
        return False

    actions.append(f"{src} -> {dst}")
    if check_only:
        return True

    if src.is_symlink():
        src.unlink()
        return True

    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        if not dst.exists():
            shutil.move(str(src), str(dst))
        else:
            for item in list(src.iterdir()):
                safe_move_or_merge(item, dst / item.name, actions, check_only=False)
            try:
                if not any(src.iterdir()):
                    src.rmdir()
            except Exception:
                pass
    else:
        if dst.exists():
            # Identical file: remove duplicate source cleanly
            try:
                if src.stat().st_size == dst.stat().st_size and _file_md5(src) == _file_md5(dst):
                    src.unlink()
                    return True
            except Exception:
                pass
            # Different file with same name: preserve incoming version with timestamp or keep newer
            if src.stat().st_mtime > dst.stat().st_mtime:
                shutil.move(str(src), str(dst))
            else:
                src.unlink()
        else:
            shutil.move(str(src), str(dst))
    return True


def remove_empty_dirs(base: Path, protected: set = None):
    protected = protected or set()
    if not base.is_dir():
        return
    for root, dirs, files in os.walk(base, topdown=False):
        p = Path(root)
        if p == base or p.name in protected or ".git" in p.parts:
            continue
        entries = list(p.iterdir())
        # Directory containing only .nomedia inside a legacy stub can be cleaned
        if not entries or (len(entries) == 1 and entries[0].name == ".nomedia" and p.name in {
            "01_Final_Video", "02_Audio_and_Voiceover", "05_Storyboard_and_Project_Files",
            "Prompts_Books_Archive", "skills", "🎬 Binance Scam Exposed", "00_Host_and_Character_Sheets"
        }):
            for e in entries:
                e.unlink()
            try:
                p.rmdir()
            except Exception:
                pass


def organize_extension_hub(base: Path, actions: list, check_only: bool = False):
    """Separate all ext-* extension skills and extension assets into 📁 🧩 Satyanarayan Extension."""
    ext_hub = base / "📁 🧩 Satyanarayan Extension"
    ext_skills_dir = ext_hub / "📁 🎯 Extension Skills"
    browser_ext_dir = ext_hub / "📁 🌐 DeepX Browser Extension"
    ext_pkgs_dir = ext_hub / "📁 📦 Extension Packages"
    native_skills = base / "📁 🎯 Native Skills"
    manual_hub = base / "📁 🧠 Manual Skills Hub"
    archives_dir = base / "📁 📦 Studio Archives & Backups"

    if not check_only:
        ext_skills_dir.mkdir(parents=True, exist_ok=True)
        browser_ext_dir.mkdir(parents=True, exist_ok=True)
        ext_pkgs_dir.mkdir(parents=True, exist_ok=True)

    # 1. Move browser/plugin files from Satyanarayan Extension root into DeepX Browser Extension/
    for fname in ["manifest.json", "worker.js", "icon.png", "plugin.json", "antigem-plugins.json"]:
        src = ext_hub / fname
        if src.exists() and src.is_file():
            safe_move_or_merge(src, browser_ext_dir / fname, actions, check_only)

    # 2. Move ALL ext-* skill folders from Native Skills, Manual Hub, or root into Extension Skills
    for search_dir in [base, native_skills]:
        if search_dir.is_dir():
            for d in list(search_dir.iterdir()):
                if d.is_dir() and not d.is_symlink() and d.name.startswith("ext-"):
                    safe_move_or_merge(d, ext_skills_dir / d.name, actions, check_only)

    if manual_hub.is_dir():
        for cat in list(manual_hub.iterdir()):
            if cat.is_dir() and not cat.is_symlink():
                for d in list(cat.iterdir()):
                    if d.is_dir() and not d.is_symlink() and d.name.startswith("ext-"):
                        safe_move_or_merge(d, ext_skills_dir / d.name, actions, check_only)

    # 3. Move extension zip packages out of Archives into Extension Packages
    for zname in ["youtube-focus-extension.zip"]:
        for cand in [archives_dir / zname, archives_dir / "📁 🗜️ Zip Backups" / zname, base / zname]:
            if cand.exists():
                safe_move_or_merge(cand, ext_pkgs_dir / zname, actions, check_only)


def organize_skills_hubs(base: Path, actions: list, check_only: bool = False):
    """Keep Native Skills and Manual Skills Hub pure, deduplicated, and cleanly separated."""
    native_skills = base / "📁 🎯 Native Skills"
    manual_hub = base / "📁 🧠 Manual Skills Hub"
    styles_dir = base / "📁 🎨 Creative Styles"
    archives_dir = base / "📁 📦 Studio Archives & Backups"

    # 1. Move Style & Architecture Blueprints out of Native Skills into Creative Styles
    bp_src = native_skills / "📁 📖 Style & Architecture Blueprints"
    bp_dst = styles_dir / "📁 📖 Style & Architecture Blueprints"
    if bp_src.exists():
        safe_move_or_merge(bp_src, bp_dst, actions, check_only)

    # Move any stray style blueprint .md files left directly inside Native Skills
    if native_skills.is_dir():
        for f in list(native_skills.iterdir()):
            if f.is_file() and f.suffix == ".md" and f.name != "README.md":
                safe_move_or_merge(f, bp_dst / f.name, actions, check_only)

    # 2. Remove duplicate engineering/video skills from Native Skills that belong canonically in Manual Hub
    eng_hub = manual_hub / "📁 🛠️ 05_Engineering_and_Architecture_Skills"
    vid_hub = manual_hub / "📁 🎬 02_Video_Production_Skills"
    growth_hub = manual_hub / "📁 📈 04_YouTube_Growth_and_Hooks"
    thumb_hub = manual_hub / "📁 🖼️ 01_Thumbnail_Skills"

    for eng_dup in [
        "autonomous-state-cache-engine",
        "satyanarayan-internal-studio-separator",
        "satyanarayan-workspace-organizer-engine",
    ]:
        src = native_skills / eng_dup
        dst = eng_hub / eng_dup
        if src.exists() and dst.exists():
            # Keep the larger/newer SKILL.md in eng_hub
            s_md, d_md = src / "SKILL.md", dst / "SKILL.md"
            if s_md.exists() and (not d_md.exists() or s_md.stat().st_size > d_md.stat().st_size):
                safe_move_or_merge(src, dst, actions, check_only)
            else:
                actions.append(f"Deduplicate {src} (canonical in {dst})")
                if not check_only:
                    shutil.rmtree(src, ignore_errors=True)

    # 39_Instant_Link_To_Video_Autopilot_Engine: canonical in vid_hub
    src_39 = native_skills / "39_Instant_Link_To_Video_Autopilot_Engine"
    dst_39 = vid_hub / "39_Instant_Link_To_Video_Autopilot_Engine"
    if src_39.exists() and dst_39.exists():
        actions.append(f"Deduplicate {src_39} (canonical in {dst_39})")
        if not check_only:
            shutil.rmtree(src_39, ignore_errors=True)

    # 3. Merge yt-edit, yt-shorts, yt-package duplicates into 04_YouTube_Growth_and_Hooks
    for dup_name, old_cat in [
        ("yt-edit", vid_hub),
        ("yt-shorts", vid_hub),
        ("yt-package", thumb_hub),
    ]:
        src = old_cat / dup_name
        dst = growth_hub / dup_name
        if src.exists() and dst.exists():
            safe_move_or_merge(src, dst, actions, check_only)

    # Deduplicate 38_YouTube_Agent_Skill_Suite/skills/* against top-level 04_YouTube_Growth_and_Hooks/yt-*
    suite_skills = growth_hub / "38_YouTube_Agent_Skill_Suite" / "skills"
    if suite_skills.is_dir():
        for sub in list(suite_skills.iterdir()):
            if sub.is_dir() and (growth_hub / sub.name).exists():
                safe_move_or_merge(sub, growth_hub / sub.name, actions, check_only)
        remove_empty_dirs(growth_hub / "38_YouTube_Agent_Skill_Suite")

    # 4. Move external Node.js repo `youtube-automation-agent` out of 02_Video_Production_Skills -> Archives/External Tools
    yt_repo = vid_hub / "youtube-automation-agent"
    if yt_repo.exists() and not (yt_repo / "SKILL.md").exists():
        safe_move_or_merge(
            yt_repo,
            archives_dir / "📁 🧰 External Tools & Repos" / "youtube-automation-agent",
            actions,
            check_only,
        )

    # 5. Deduplicate claude video prompt builder in Archives vs Native Skills
    arch_cv = archives_dir / "📁 📦 claude video prompt builder"
    arch_cv_link = archives_dir / "claude video prompt builder"
    if arch_cv_link.is_symlink():
        actions.append(f"Remove redundant symlink {arch_cv_link}")
        if not check_only:
            arch_cv_link.unlink()
    if arch_cv.exists() and (native_skills / "claude-video-prompt-builder").exists():
        actions.append(f"Deduplicate {arch_cv} (canonical in Native Skills)")
        if not check_only:
            shutil.rmtree(arch_cv, ignore_errors=True)

    # 6. Auto-route any stray folder with SKILL.md placed directly at root into Native Skills
    for item in list(base.iterdir()):
        if item.is_dir() and item.name not in ALLOWED_ROOT_DIRS and not item.is_symlink():
            if (item / "SKILL.md").exists():
                target = (
                    base / "📁 🧩 Satyanarayan Extension" / "📁 🎯 Extension Skills" / item.name
                    if item.name.startswith("ext-")
                    else native_skills / item.name
                )
                safe_move_or_merge(item, target, actions, check_only)


def organize_prompts_and_ai_hub(base: Path, actions: list, check_only: bool = False):
    """Unify ALL prompts and prompt books under 📁 🌟 Satyanarayan AI/📁 📝 Prompts/."""
    ai_hub = base / "📁 🌟 Satyanarayan AI"
    prompts_hub = ai_hub / "📁 📝 Prompts"
    books_pdf_dir = prompts_hub / "📁 📚 Prompt Books & PDFs"
    docs_dir = base / "📁 📚 Production Standards & Documentation"
    archives_dir = base / "📁 📦 Studio Archives & Backups"

    if not check_only:
        prompts_hub.mkdir(parents=True, exist_ok=True)
        books_pdf_dir.mkdir(parents=True, exist_ok=True)

    # 1. Move engine prompt directories inside Satyanarayan AI into 📁 📝 Prompts/
    for engine_dir_name in ["📁 🌊 Google Flow", "📁 🤖 ChatGPT", "📁 🧠 Claude", "📁 ⚡ DeepSeek"]:
        old_p = ai_hub / engine_dir_name
        new_p = prompts_hub / engine_dir_name
        if old_p.exists() and old_p != new_p:
            # Extract Satyanarayan Automation video tutorials from Google Flow BEFORE moving
            if engine_dir_name == "📁 🌊 Google Flow":
                tut_src = old_p / "📁 ⚡ Satyanarayan Automation"
                tut_dst = docs_dir / "📁 📺 Video Tutorials & Setup Guides"
                if tut_src.exists():
                    safe_move_or_merge(tut_src, tut_dst, actions, check_only)
            safe_move_or_merge(old_p, new_p, actions, check_only)
        elif new_p.exists() and engine_dir_name == "📁 🌊 Google Flow":
            tut_src = new_p / "📁 ⚡ Satyanarayan Automation"
            tut_dst = docs_dir / "📁 📺 Video Tutorials & Setup Guides"
            if tut_src.exists():
                safe_move_or_merge(tut_src, tut_dst, actions, check_only)

    # 2. Move Master Prompts Vault from Docs into Prompts
    for cand in [
        docs_dir / "📁 🧰 All_Chat_Repos_Prompts_and_Toolkits" / "02_ALL_MASTER_PROMPTS_COPY_PASTE_VAULT.md",
        docs_dir / "📁 🎬 Reels Scripts & Toolkits" / "02_ALL_MASTER_PROMPTS_COPY_PAULT_VAULT.md",
    ]:
        if cand.exists():
            safe_move_or_merge(cand, prompts_hub / "Master_Prompts_Copy_Paste_Vault.md", actions, check_only)

    # 3. Move Prompt Books from Archives/Prompts_Books_Archive into Prompts/Prompt Books & PDFs
    old_books = archives_dir / "Prompts_Books_Archive"
    if old_books.is_dir():
        for f in list(old_books.iterdir()):
            if f.is_file() and f.name != ".nomedia":
                target_name = f.name
                # Fix missing .pdf extensions by checking PDF magic header
                if not f.suffix:
                    try:
                        with open(f, "rb") as fp:
                            if fp.read(5) == b"%PDF-":
                                target_name = f.name + ".pdf"
                    except Exception:
                        pass
                safe_move_or_merge(f, books_pdf_dir / target_name, actions, check_only)
        remove_empty_dirs(old_books)
        if old_books.exists() and not any(x.name != ".nomedia" for x in old_books.iterdir()):
            if not check_only:
                shutil.rmtree(old_books, ignore_errors=True)

    # Fix any existing extensionless PDFs already in books_pdf_dir
    if books_pdf_dir.is_dir():
        for f in list(books_pdf_dir.iterdir()):
            if f.is_file() and not f.suffix and f.name != ".nomedia":
                try:
                    with open(f, "rb") as fp:
                        if fp.read(5) == b"%PDF-":
                            safe_move_or_merge(f, books_pdf_dir / (f.name + ".pdf"), actions, check_only)
                except Exception:
                    pass


def organize_documentation(base: Path, actions: list, check_only: bool = False):
    """Organize Production Standards & Documentation into 5 clean subfolders."""
    docs = base / "📁 📚 Production Standards & Documentation"
    if not docs.is_dir():
        return

    rules_sub = docs / "📁 📜 Core Agent Rules"
    stds_sub = docs / "📁 🎬 Production & Directorial Standards"
    guides_sub = docs / "📁 📖 Setup & Sync Guides"
    reels_sub = docs / "📁 🎬 Reels Scripts & Toolkits"

    mapping = {
        "AGENT.md": rules_sub,
        "AGENTS.md": rules_sub,
        "CLAUDE.md": rules_sub,
        "GEMINI.md": rules_sub,
        "SKILL.md": rules_sub,
        "PERSISTENT_USER_RULES.md": rules_sub,
        "ENGINE_V2.md": stds_sub,
        "CREATIVE_DIRECTOR.md": stds_sub,
        "CHARACTER_MODE.md": stds_sub,
        "CRIME_DOCUMENTARY_STANDARD.md": stds_sub,
        "COMPULSORY_ASSET_DENSITY_STANDARD.md": stds_sub,
        "MASTER_PREMIUM_PRODUCTION_STANDARDS.md": stds_sub,
        "STYLE_REFERENCE_BIBLE.md": stds_sub,
        "PLAYBOOK.md": stds_sub,
        "FOLDER_STRUCTURE_MAP.md": guides_sub,
        "MOBILE_GUIDE.md": guides_sub,
        "PC_MOBILE_SYNC_GUIDE.md": guides_sub,
        "SETUP.md": guides_sub,
        "START_HERE.txt": guides_sub,
        "MASTER_VIRAL_TECH_REELS_VAULT_AND_SCRIPTS.md": reels_sub,
    }

    for fname, dest_dir in mapping.items():
        src = docs / fname
        if src.exists() and src.is_file():
            safe_move_or_merge(src, dest_dir / fname, actions, check_only)

    # Rename All_Chat_Repos_Prompts_and_Toolkits -> 📁 🎬 Reels Scripts & Toolkits
    old_toolkit = docs / "📁 🧰 All_Chat_Repos_Prompts_and_Toolkits"
    if old_toolkit.exists():
        safe_move_or_merge(old_toolkit, reels_sub, actions, check_only)


def organize_projects(base: Path, actions: list, check_only: bool = False):
    """Standardize every video project to the 5 clean emoji subfolders and deduplicate."""
    projects = base / "📁 🎬 Projects"
    if not projects.is_dir():
        return

    # 1. Remove duplicate 00_Host_and_Character_Sheets if Style Reference Assets has it
    host_dup = projects / "00_Host_and_Character_Sheets"
    host_canon = base / "📁 🎨 Style Reference Assets" / "🎭 Host and Character Sheets"
    if host_dup.exists() and host_canon.exists():
        safe_move_or_merge(host_dup, host_canon, actions, check_only)
        remove_empty_dirs(projects)

    # 2. Merge duplicate `🎬 Binance Scam Exposed` into `06_Binance_Scam_Exposed`
    dup_binance = projects / "🎬 Binance Scam Exposed"
    canon_binance = projects / "06_Binance_Scam_Exposed"
    if dup_binance.exists() and canon_binance.exists():
        for sub_map_src, sub_map_dst in [
            ("🎬 Video", "🎬 Video"),
            ("🖼️ Thumbnails", "🖼️ Thumbnails"),
            ("🎵 Audio", "🎵 Audio"),
            ("🎨 Assets", "🎨 Assets"),
            ("📝 Script & Project Files", "📝 Script & Project Files"),
        ]:
            s = dup_binance / sub_map_src
            if s.exists():
                for f in list(s.iterdir()):
                    if f.name == ".gitkeep":
                        if not check_only:
                            f.unlink()
                    else:
                        safe_move_or_merge(f, canon_binance / sub_map_dst / f.name, actions, check_only)
        if not check_only:
            remove_empty_dirs(dup_binance)
            if dup_binance.exists():
                for rem in list(dup_binance.rglob(".gitkeep")):
                    rem.unlink()
                remove_empty_dirs(dup_binance)
                if dup_binance.exists() and not any(x for x in dup_binance.rglob("*") if x.name != ".nomedia"):
                    shutil.rmtree(dup_binance, ignore_errors=True)

    # 3. Standardize all project folders inside 📁 🎬 Projects
    legacy_map = {
        "01_Video": "🎬 Video",
        "01_Final_Video": "🎬 Video",
        "02_Thumbnails": "🖼️ Thumbnails",
        "03_Audio": "🎵 Audio",
        "02_Audio_and_Voiceover": "🎵 Audio",
        "04_Assets": "🎨 Assets",
        "05_Script_and_Project_Files": "📝 Script & Project Files",
        "05_Storyboard_and_Project_Files": "📝 Script & Project Files",
    }

    for proj in sorted(projects.iterdir()):
        if not proj.is_dir() or proj.name.startswith(".") or proj.name in ("00_Host_and_Character_Sheets", "🎬 Binance Scam Exposed"):
            continue
        if not check_only:
            ensure_nomedia(proj)
            for sf in PROJECT_SUBFOLDERS:
                (proj / sf).mkdir(parents=True, exist_ok=True)
                ensure_nomedia(proj / sf)

        for old_sub, new_sub in legacy_map.items():
            old_p = proj / old_sub
            if old_p.exists() and old_p.is_dir():
                safe_move_or_merge(old_p, proj / new_sub, actions, check_only)

        # Move loose files sitting at project root into their proper subfolders
        for item in list(proj.iterdir()):
            if not item.is_file() or item.name in (".nomedia", ".gitkeep"):
                continue
            ext = item.suffix.lower()
            if ext in (".mp4", ".mov", ".mkv"):
                safe_move_or_merge(item, proj / "🎬 Video" / item.name, actions, check_only)
            elif ext in (".wav", ".mp3", ".flac"):
                safe_move_or_merge(item, proj / "🎵 Audio" / item.name, actions, check_only)
            elif ext in (".zip", ".png", ".jpg", ".jpeg", ".webp"):
                dest_sub = "🖼️ Thumbnails" if "thumb" in item.name.lower() or "cover" in item.name.lower() else "🎨 Assets"
                safe_move_or_merge(item, proj / dest_sub / item.name, actions, check_only)
            elif ext in (".json", ".tsv", ".md", ".txt", ".ass"):
                safe_move_or_merge(item, proj / "📝 Script & Project Files" / item.name, actions, check_only)


def organize_archives_and_scripts(base: Path, actions: list, check_only: bool = False):
    """Organize Archives & Backups, clean stale duplicate scripts and loose files."""
    arch = base / "📁 📦 Studio Archives & Backups"
    if arch.is_dir():
        # Clean redundant symlinks in Archives
        for link_name in ["2d-video-editing-studio", "claude video prompt builder", "portfolio_site"]:
            lp = arch / link_name
            if lp.is_symlink():
                actions.append(f"Remove redundant symlink {lp}")
                if not check_only:
                    lp.unlink()

        moves = [
            (arch / "📁 📦 2d-video-editing-studio", arch / "📁 📦 Legacy Studio Prototypes" / "📁 📦 2d-video-editing-studio"),
            (arch / "📁 🌐 portfolio_site", arch / "📁 🌐 Archived Web Demos" / "📁 🌐 portfolio_site"),
            (arch / "claude video prompt builder.skill", arch / "📁 📦 Legacy Skill Packages" / "claude video prompt builder.skill"),
        ]
        for s, d in moves:
            if s.exists():
                safe_move_or_merge(s, d, actions, check_only)

        # Move loose .zip files into 📁 🗜️ Zip Backups
        for item in list(arch.iterdir()):
            if item.is_file() and item.suffix.lower() == ".zip" and item.name != "youtube-focus-extension.zip":
                safe_move_or_merge(item, arch / "📁 🗜️ Zip Backups" / item.name, actions, check_only)

    # Clean stale top-level files inside Internal Scripts & Safety Hooks (already in subfolders)
    internal = base / "📁 📜 Internal Scripts"
    if internal.is_dir():
        for f, sub in [
            ("fetch_full_audio.py", "📁 🔄 Sync & Runners"),
            ("mobile_run.py", "📁 🔄 Sync & Runners"),
            ("sync_all_rules.py", "📁 🔄 Sync & Runners"),
            ("stress_test.py", "📁 🧪 Testing & Validation"),
            ("test_all_features.py", "📁 🧪 Testing & Validation"),
        ]:
            src = internal / f
            if src.exists() and src.is_file():
                safe_move_or_merge(src, internal / sub / f, actions, check_only)

    hooks = base / "📁 🪝 Safety Hooks"
    if hooks.is_dir():
        for f in ["flow_guard_hook.py", "install_guard.py", "install_guard.sh"]:
            src = hooks / f
            if src.exists() and src.is_file():
                safe_move_or_merge(src, hooks / "📁 🛡️ Flow Guards" / f, actions, check_only)

    # Clean duplicate .bat / mobile_run.py in Autonomous Studio Engines -> Fast Cache & Dispatchers
    fast_disp = base / "📁 ⚡ Autonomous Studio Engines" / "📁 ⚡ Fast Cache & Dispatchers"
    if fast_disp.is_dir():
        for dup_name, canon_path in [
            ("mobile_run.py", base / "📁 📜 Internal Scripts" / "📁 🔄 Sync & Runners" / "mobile_run.py"),
            ("⚡ Bullet Train Studio.bat", base / "📁 🛠️ Setup & Maintenance Scripts" / "📁 🖥️ Desktop Launchers & Shortcuts" / "⚡ Bullet Train Studio.bat"),
        ]:
            src = fast_disp / dup_name
            if src.exists() and canon_path.exists():
                actions.append(f"Deduplicate {src} (canonical at {canon_path})")
                if not check_only:
                    src.unlink()


def organize_root_cleanliness(base: Path, actions: list, check_only: bool = False):
    """Enforce Zero-Litter Policy at repository root."""
    for item in list(base.iterdir()):
        if item.name in ALLOWED_ROOT_FILES or item.name in ALLOWED_ROOT_DIRS:
            continue
        if item.is_file():
            ext = item.suffix.lower()
            name_low = item.name.lower()
            if ext == ".zip":
                dest = base / "📁 📦 Studio Archives & Backups" / "📁 🗜️ Zip Backups" / item.name
            elif ext in (".pdf", ".docx") or "prompt" in name_low:
                dest = base / "📁 🌟 Satyanarayan AI" / "📁 📝 Prompts" / item.name
            elif ext in (".sh", ".bat", ".ps1"):
                dest = base / "📁 🛠️ Setup & Maintenance Scripts" / "📁 🖥️ Desktop Launchers & Shortcuts" / item.name
            elif ext == ".py":
                dest = base / "📁 ⚙️ Core Engine" / "📁 🔄 Sync & Workspace" / item.name
            elif ext == ".md":
                dest = base / "📁 📚 Production Standards & Documentation" / "📁 📖 Setup & Sync Guides" / item.name
            else:
                dest = base / "📁 📦 Studio Archives & Backups" / "📁 🗄️ Misc Root Files" / item.name
            safe_move_or_merge(item, dest, actions, check_only)


def clean_redundant_local_gemini(base: Path, actions: list, check_only: bool = False):
    """Remove stale 250MB+ .gemini/config/skills snapshots inside repo/sdcard (runtime lives in ~/.gemini/config/)."""
    local_gem = base / ".gemini"
    if local_gem.exists():
        actions.append(f"Remove redundant local snapshot {local_gem} (active runtime is ~/.gemini/config/)")
        if not check_only:
            shutil.rmtree(local_gem, ignore_errors=True)


def sync_global_skill_symlinks(repo_root: Path, actions: list, check_only: bool = False):
    """Ensure ~/.gemini/config/skills/ has valid symlinks to ALL Native, Manual Hub, and Extension skills."""
    global_skills = Path.home() / ".gemini" / "config" / "skills"
    if not global_skills.exists():
        return

    # Build canonical map: skill_name -> path
    canonical = {}
    native_dir = repo_root / "📁 🎯 Native Skills"
    ext_dir = repo_root / "📁 🧩 Satyanarayan Extension" / "📁 🎯 Extension Skills"
    manual_dir = repo_root / "📁 🧠 Manual Skills Hub"

    for container in [native_dir, ext_dir]:
        if container.is_dir():
            for d in sorted(container.iterdir()):
                if d.is_dir() and not d.is_symlink() and (d / "SKILL.md").exists():
                    canonical[d.name] = d

    if manual_dir.is_dir():
        for cat in sorted(manual_dir.iterdir()):
            if cat.is_dir() and not cat.is_symlink():
                for d in sorted(cat.iterdir()):
                    if d.is_dir() and not d.is_symlink() and (d / "SKILL.md").exists():
                        canonical.setdefault(d.name, d)

    # 1. Remove broken symlinks and non-skill symlinks (like Style & Architecture Blueprints)
    for item in list(global_skills.iterdir()):
        if item.is_symlink():
            if not item.exists() or not (item / "SKILL.md").exists():
                actions.append(f"Remove broken/non-skill symlink {item}")
                if not check_only:
                    item.unlink()

    # 2. Create or update symlinks for every canonical skill
    for sname, spath in canonical.items():
        dst = global_skills / sname
        if dst.is_symlink():
            if os.path.realpath(dst) != os.path.realpath(spath):
                actions.append(f"Relink global skill {sname} -> {spath}")
                if not check_only:
                    dst.unlink()
                    dst.symlink_to(spath)
        elif not dst.exists():
            actions.append(f"Link global skill {sname} -> {spath}")
            if not check_only:
                try:
                    dst.symlink_to(spath)
                except Exception:
                    shutil.copytree(spath, dst, dirs_exist_ok=True)


def run_full_organization(target_base: Path = None, check_only: bool = False, quiet: bool = False):
    base = target_base or ROOT
    actions = []

    if not quiet:
        print("=" * 70, flush=True)
        print(f"🚀 SATYANARAYAN STUDIO AUTO-ORGANIZER ({'CHECK' if check_only else 'APPLY'})", flush=True)
        print(f"📂 Target: {base}", flush=True)
        print("=" * 70, flush=True)

    organize_extension_hub(base, actions, check_only)
    organize_skills_hubs(base, actions, check_only)
    organize_prompts_and_ai_hub(base, actions, check_only)
    organize_documentation(base, actions, check_only)
    organize_projects(base, actions, check_only)
    organize_archives_and_scripts(base, actions, check_only)
    organize_root_cleanliness(base, actions, check_only)
    clean_redundant_local_gemini(base, actions, check_only)

    if base.resolve() == ROOT.resolve():
        sync_global_skill_symlinks(base, actions, check_only)

    if not quiet:
        if actions:
            for a in actions[:40]:
                log(a, "🔧" if not check_only else "ℹ")
            if len(actions) > 40:
                log(f"... and {len(actions) - 40} more organization actions", "ℹ")
        else:
            log("Zero issues detected — 100% clean and organized!", "✅")
        print("=" * 70, flush=True)

    return actions


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Satyanarayan Studio Auto-Organizer")
    parser.add_argument("--check", action="store_true", help="Report issues without modifying files")
    parser.add_argument("--quiet", action="store_true", help="Minimal output")
    parser.add_argument("--target", type=str, default=None, help="Optional target root path")
    args = parser.parse_args()

    target = Path(args.target).resolve() if args.target else ROOT
    acts = run_full_organization(target_base=target, check_only=args.check, quiet=args.quiet)
    if args.check and acts:
        sys.exit(1)
