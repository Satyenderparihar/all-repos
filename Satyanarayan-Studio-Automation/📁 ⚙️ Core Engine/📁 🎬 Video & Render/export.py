#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""export.py -- Satyanarayan Studio Universal Android & Storage Exporter (Clean File Manager Mode).

Exports project videos, audio, cutouts, raw assets, and project files into a clean,
categorized structure in Phone Internal Storage (File Manager):
  /storage/emulated/0/Master_Studio_Hub/01_Satyanarayan_Studio/ or /storage/emulated/0/Satyanarayan_Studio/

🛡️ Clean Gallery Guarantee:
  Uses `.nomedia` markers and avoids Android Movies/Pictures folders so your
  Gallery and Photos apps stay 100% clean and uncluttered. All files remain
  fully accessible and playable directly from your Phone's File Manager.
"""
import os
import re
import shutil
import subprocess
import sys
import zipfile


def ensure_storage_permission():
    """Ensure Android storage permission is active."""
    test_path = "/storage/emulated/0"
    if not os.path.exists(test_path) or not os.access(test_path, os.R_OK):
        try:
            subprocess.run(
                ["am", "broadcast", "--user", "0", "-a", "com.termux.app.reload_style",
                 "--es", "com.termux.app.reload_style", "storage", "com.termux"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=3
            )
        except Exception:
            pass
    return os.path.exists(test_path) and os.access(test_path, os.W_OK)


def ensure_nomedia(directory):
    """Place a .nomedia file to ensure Android Gallery ignores this directory and subdirs."""
    try:
        nomedia_path = os.path.join(directory, ".nomedia")
        if not os.path.exists(nomedia_path):
            with open(nomedia_path, "w") as f:
                f.write("")
        # Notify Android MediaStore to purge media from this path
        subprocess.run(
            ["am", "broadcast", "-a", "android.intent.action.MEDIA_SCANNER_SCAN_FILE",
             "-d", f"file://{nomedia_path}"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=2
        )
    except Exception:
        pass


def export_project(project_dir=None, custom_name=None):
    """Export project files into categorized phone storage folders (File Manager only)."""
    if not project_dir:
        project_dir = os.getcwd()
    project_dir = os.path.abspath(project_dir)

    raw_name = custom_name or os.path.basename(project_dir)
    safe_name = re.sub(r'[^a-zA-Z0-9_-]', '_', raw_name)
    title_name = safe_name.replace("_", " ").title().replace(" ", "_")

    ensure_storage_permission()

    # Determine base storage paths
    base_storage = "/storage/emulated/0"
    if not os.path.exists(base_storage) or not os.access(base_storage, os.W_OK):
        home_storage = os.path.expanduser("~/storage/shared")
        if os.path.exists(home_storage) and os.access(home_storage, os.W_OK):
            base_storage = home_storage
        else:
            print("⚠ External storage not writable. Ensure Termux storage permission is granted.")
            return False

    try:
        from core.studio_paths import resolve_studio_dir, resolve_exports_dir, resolve_projects_dir
        studio_root = resolve_studio_dir()
        all_videos_dir = resolve_exports_dir(studio_root)
        projects_base = resolve_projects_dir(studio_root)
        projects_dir = os.path.join(projects_base, f"{title_name}")
    except Exception:
        hub_path = os.path.join(base_storage, "Satyanarayan_Studio_Hub", "🎬 01_Satyanarayan_Studio")
        if os.path.exists(hub_path):
            studio_root = hub_path
        else:
            studio_root = os.path.join(base_storage, "Master_Studio_Hub", "🎬 01_Satyanarayan_Studio")
        all_videos_dir = os.path.join(studio_root, "📁 01_Exported_Videos")
        projects_dir = os.path.join(studio_root, "🎬 02_Video_Projects", f"{title_name}")

    # Define standardized categorized project subfolders (Zero Numbering + Emojis)
    cat_folders = {
        "video": os.path.join(projects_dir, "🎬 Video"),
        "thumbnails": os.path.join(projects_dir, "🖼️ Thumbnails"),
        "audio": os.path.join(projects_dir, "🎵 Audio"),
        "assets": os.path.join(projects_dir, "🎨 Assets"),
        "project": os.path.join(projects_dir, "📝 Script & Project Files"),
    }

    os.makedirs(all_videos_dir, exist_ok=True)
    for folder in cat_folders.values():
        os.makedirs(folder, exist_ok=True)

    # 🛡️ Place .nomedia files so Gallery never indexes Satyanarayan_Studio
    ensure_nomedia(studio_root)
    ensure_nomedia(all_videos_dir)
    ensure_nomedia(os.path.dirname(projects_dir))
    ensure_nomedia(projects_dir)

    print(f"\n📦 Exporting '{title_name}' to Phone File Manager (Gallery-Clean Mode)...")

    # 1. Final Master Video
    master_src = os.path.join(project_dir, "master.mp4")
    if not os.path.exists(master_src):
        master_src = os.path.join(project_dir, "preview.mp4")

    if os.path.exists(master_src):
        aspect_tag = "16x9"
        edit_file = os.path.join(project_dir, "EDIT.json")
        if os.path.exists(edit_file):
            try:
                import json
                with open(edit_file, encoding="utf-8") as ef:
                    edata = json.load(ef)
                    if edata.get("resolution") == [1080, 1920]:
                        aspect_tag = "9x16"
            except Exception:
                pass

        master_dest_project = os.path.join(cat_folders["video"], f"{title_name}_Master_{aspect_tag}.mp4")
        master_dest_global = os.path.join(all_videos_dir, f"{title_name}_Master_{aspect_tag}.mp4")

        shutil.copy2(master_src, master_dest_project)
        shutil.copy2(master_src, master_dest_global)
        print(f"  ✓ Master Video (Project): {master_dest_project} ({os.path.getsize(master_dest_project)//(1024*1024)} MB)")
        print(f"  ✓ Master Video (Exported Videos): {master_dest_global}")
    else:
        print("  ℹ Master video not found (master.mp4 / preview.mp4). Skipping video export.")

    # 2. Audio & Voiceover
    for audio_file in ["VO.wav", "mix.wav", "VO.tsv", "WORDS.tsv", "LINES.tsv"]:
        src_path = os.path.join(project_dir, audio_file)
        if os.path.exists(src_path):
            dst_path = os.path.join(cat_folders["audio"], f"{title_name}_{audio_file}")
            shutil.copy2(src_path, dst_path)
            print(f"  ✓ Audio/Voice: {dst_path}")

    # 3. Project Storyboard, Edit & Prompts
    for doc_file in ["EDIT.json", "SHOTS.json", "PLAN.md", "PROMPTS.md", "BEATS.json", "ELEMENTS.tsv"]:
        src_path = os.path.join(project_dir, doc_file)
        if os.path.exists(src_path):
            dst_path = os.path.join(cat_folders["project"], f"{title_name}_{doc_file}")
            shutil.copy2(src_path, dst_path)
            print(f"  ✓ Storyboard/Doc: {dst_path}")

    # 4. Create Standalone Compressed Project ZIP Archive
    zip_dest = os.path.join(cat_folders["project"], f"{title_name}_Full_Project_Archive.zip")
    with zipfile.ZipFile(zip_dest, "w", zipfile.ZIP_DEFLATED) as zf:
        for root_dir, _, files in os.walk(project_dir):
            if any(skip in root_dir for skip in [".git", "__pycache__", "_cache", "build"]):
                continue
            for file in files:
                full_path = os.path.join(root_dir, file)
                rel_path = os.path.relpath(full_path, project_dir)
                zf.write(full_path, rel_path)
    print(f"  ✓ Full Project Archive ZIP: {zip_dest} ({os.path.getsize(zip_dest)//(1024*1024)} MB)")

    print(f"\n🎉 Clean Phone Export Finalized!")
    print(f"📁 Location in File Manager:")
    print(f"   • Master Videos:   {all_videos_dir}")
    print(f"   • Project Folder:  {projects_dir}")
    print(f"   (Zero gallery pollution: MediaStore will not clutter your Photos/Gallery app)\n")
    return True


if __name__ == "__main__":
    pdir = sys.argv[1] if len(sys.argv) > 1 else None
    cname = sys.argv[2] if len(sys.argv) > 2 else None
    export_project(pdir, cname)
