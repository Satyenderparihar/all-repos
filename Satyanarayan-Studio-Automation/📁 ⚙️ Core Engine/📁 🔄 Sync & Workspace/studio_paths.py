#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""studio_paths.py — Universal Path Resolver for Satyanarayan Studio Hub.

Resolves paths flexibly across PC & Mobile, automatically matching both
emoji-prefixed names (e.g. '🎬 01_Satyanarayan_Studio') and legacy plain ASCII
names (e.g. '01_Satyanarayan_Studio') seamlessly.
"""

import os
import sys

IS_WINDOWS = os.name == "nt" or sys.platform.startswith("win")
IS_ANDROID = (
    os.path.exists("/data/data/com.termux")
    or "TERMUX_VERSION" in os.environ
    or os.path.exists("/storage/emulated/0")
)


def get_base_storage():
    """Find the root storage directory for Android or PC."""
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
        return os.environ.get("USERPROFILE", os.path.expanduser("~"))
    else:
        return os.path.expanduser("~")


def resolve_hub_dir():
    """Find Satyanarayan_Studio_Hub or Master_Studio_Hub directory."""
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

    base = get_base_storage()
    for name in ["Satyanarayan_Studio_Hub", "Master_Studio_Hub"]:
        p = os.path.join(base, name)
        if os.path.isdir(p):
            return p

    # Default fallback
    return os.path.join(base, "Satyanarayan_Studio_Hub")


def find_subfolder(parent_dir, keywords, fallback_name):
    """Find a subfolder inside parent_dir matching any keyword, or return fallback path."""
    if not os.path.isdir(parent_dir):
        return os.path.join(parent_dir, fallback_name)
    try:
        entries = os.listdir(parent_dir)
        for kw in keywords:
            for entry in entries:
                if kw.lower() in entry.lower():
                    full_p = os.path.join(parent_dir, entry)
                    if os.path.isdir(full_p):
                        return full_p
    except Exception:
        pass
    return os.path.join(parent_dir, fallback_name)


def resolve_studio_dir(hub_dir=None):
    """Locate the Satyanarayan_Studio directory."""
    if not hub_dir:
        hub_dir = resolve_hub_dir()
    return find_subfolder(
        hub_dir,
        ["Satyanarayan_Studio", "01_Satyanarayan_Studio"],
        "🎬 Satyanarayan_Studio"
    )


def resolve_projects_dir(studio_dir=None):
    """Locate the Video_Projects directory."""
    if not studio_dir:
        studio_dir = resolve_studio_dir()
    return find_subfolder(
        studio_dir,
        ["Video_Projects", "02_Video_Projects", "02_Projects", "Projects"],
        "🎬 Video_Projects"
    )


def resolve_exports_dir(studio_dir=None):
    """Locate the Exported_Videos directory."""
    if not studio_dir:
        studio_dir = resolve_studio_dir()
    return find_subfolder(
        studio_dir,
        ["Exported_Videos", "01_Exported_Videos"],
        "📁 Exported_Videos"
    )


def resolve_audio_dir(studio_dir=None):
    if not studio_dir:
        studio_dir = resolve_studio_dir()
    return find_subfolder(
        studio_dir,
        ["Audio_and_Voiceover", "03_Audio_and_Voiceover"],
        "🎙️ Audio_and_Voiceover"
    )


def resolve_thumbnails_dir(studio_dir=None):
    if not studio_dir:
        studio_dir = resolve_studio_dir()
    return find_subfolder(
        studio_dir,
        ["Thumbnails", "04_Thumbnails"],
        "🖼️ Thumbnails"
    )

