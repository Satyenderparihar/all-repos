#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thin delegate to the single canonical sync engine in Core Engine."""
import os
import runpy
from pathlib import Path

ROOT = next((p for p in Path(__file__).resolve().parents if (p / "studio.py").exists()), Path(__file__).resolve().parents[2])
TARGET = ROOT / "📁 ⚙️ Core Engine" / "📁 🔄 Sync & Workspace" / "satyanarayan_realtime_sync.py"
if __name__ == "__main__":
    runpy.run_path(str(TARGET), run_name="__main__")
