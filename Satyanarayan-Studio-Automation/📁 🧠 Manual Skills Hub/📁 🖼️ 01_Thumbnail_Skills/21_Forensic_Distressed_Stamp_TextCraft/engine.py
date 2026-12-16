#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Dedicated Autopilot Engine for forensic-distressed-stamp-textcraft.
"""
import os, sys, subprocess

from pathlib import Path
_ROOT = next((p for p in Path(__file__).resolve().parents if (p / "studio.py").exists()), Path(__file__).resolve().parents[3])
TARGET = str(_ROOT / "📁 🧠 Manual Skills Hub" / "📁 🖼️ 01_Thumbnail_Skills" / "03_TextCraft_and_Typography" / "viral_textcraft_engine.py")

def main():
    args = sys.argv[1:]
    if "--style" not in args:
        args.extend(["--style", "forensic_grunge"])
    res = subprocess.run([sys.executable, TARGET, *args])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
