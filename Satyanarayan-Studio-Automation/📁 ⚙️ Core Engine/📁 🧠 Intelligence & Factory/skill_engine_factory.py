#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""skill_engine_factory.py — Autonomous Skill-First & Engine-First Automation Factory.

MANDATORY USER LAW (Saved in Permanent Memory):
Whenever ANY new task, feature, or workflow is requested:
1. Automatically create / update the dedicated SKILL.md.
2. Build / update the standalone Python Engine (.py).
3. Execute at bullet-train speed.
4. Permanently enforce Satyanarayan Verma / Satyanarayan Studio branding everywhere.

Usage:
    python core/skill_engine_factory.py new <skill_name> "<description>"    # Build skill + engine pair
    python core/skill_engine_factory.py rebrand                              # Deep sweep Satyanarayan -> Satyanarayan
"""

import os
import sys
import json
import re
from datetime import datetime

# UTF-8 Console Safety
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

from pathlib import Path
ROOT = str(next((p for p in Path(__file__).resolve().parents if (p / "studio.py").exists()), Path(__file__).resolve().parents[2]))
HUB_DIR = os.path.join(ROOT, "📁 🧠 Manual Skills Hub") if os.path.isdir(os.path.join(ROOT, "📁 🧠 Manual Skills Hub")) else os.path.join(ROOT, "manual_skills_hub")
GLOBAL_SKILLS_DIR = os.path.expanduser("~/.gemini/config/skills")
GLOBAL_REGISTRY = os.path.expanduser("~/.gemini/config/manual_skills_registry.json")
MEMORY_FILE = os.path.join(ROOT, "📁 💾 Persistent Memory", "user_work_memory.json") if os.path.isdir(os.path.join(ROOT, "📁 💾 Persistent Memory")) else os.path.join(ROOT, "memory", "user_work_memory.json")

REPLACEMENTS = [
    ("Satyanarayan Studio Automation", "Satyanarayan Studio Automation"),
    ("SATYANARAYAN STUDIO AUTOMATION", "SATYANARAYAN STUDIO AUTOMATION"),
    ("Satyanarayan-Studio-Automation", "Satyanarayan-Studio-Automation"),
    ("Satyanarayan Studio", "Satyanarayan Studio"),
    ("SATYANARAYAN STUDIO", "SATYANARAYAN STUDIO"),
    ("Satyanarayan Mobile Studio", "Satyanarayan Mobile Studio"),
    ("SATYANARAYAN MOBILE STUDIO", "SATYANARAYAN MOBILE STUDIO"),
    ("Satyanarayan Master Studio", "Satyanarayan Master Studio"),
    ("SATYANARAYAN MASTER STUDIO", "SATYANARAYAN MASTER STUDIO"),
    ("satyanarayan_studio", "satyanarayan_studio"),
    ("Satyanarayan_Studio", "Satyanarayan_Studio"),
    ("satyanarayan_mobile_studio", "satyanarayan_mobile_studio"),
    ("Satyanarayan", "Satyanarayan"),
    ("satyanarayan", "satyanarayan"),
    ("SATYANARAYAN", "SATYANARAYAN"),
]


class SkillEngineFactory:
    """Automates the creation of SKILL.md and matching Python engine modules."""

    @classmethod
    def create_skill_and_engine(cls, name, description, category="📁 🛠️ 05_Engineering_and_Architecture_Skills"):
        slug = name.lower().strip().replace(" ", "-").replace("_", "-")
        if not os.path.isdir(os.path.join(HUB_DIR, category)) and os.path.isdir(os.path.join(HUB_DIR, "📁 🛠️ 05_Engineering_and_Architecture_Skills")):
            category = "📁 🛠️ 05_Engineering_and_Architecture_Skills"
        hub_category_dir = os.path.join(HUB_DIR, category)
        hub_skill_dir = os.path.join(hub_category_dir, slug)
        global_skill_dir = os.path.join(GLOBAL_SKILLS_DIR, slug)

        os.makedirs(hub_skill_dir, exist_ok=True)
        os.makedirs(global_skill_dir, exist_ok=True)

        title = name.replace("-", " ").replace("_", " ").title()

        # 1. Generate SKILL.md
        skill_content = f"""---
name: {slug}
description: {description}
---

# ⚡ {title} — Autonomous Skill

## 1. Overview & Capability
{description}

## 2. Core Execution Principles
- **Engine-First**: Always paired with a modular, standalone Python script in `core/` or `scripts/`.
- **Bullet-Train Speed**: Designed for zero-overhead, turnkey execution.
- **Permanent Creator Attribution**: 100% Satyanarayan Studio Automation.

## 3. Python Engine Reference
- **Engine Script**: `core/{slug.replace('-', '_')}.py`
- **Execution Command**: `python studio.py {slug.split('-')[0]}`

## 4. Verification & Testing
```bash
python core/{slug.replace('-', '_')}.py --test
```
"""
        with open(os.path.join(hub_skill_dir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(skill_content)
        with open(os.path.join(global_skill_dir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(skill_content)

        # 2. Generate Python Engine (.py)
        engine_file = os.path.join(ROOT, "core", f"{slug.replace('-', '_')}.py")
        if not os.path.exists(engine_file):
            engine_code = f"""#!/usr/bin/env python3
# -*- coding: utf-8 -*-
\"\"\"{slug.replace('-', '_')}.py — {title} Engine for Satyanarayan Studio Automation.

{description}
\"\"\"

import os
import sys

# UTF-8 Console Safety
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

def execute(args=None):
    print("🚀 [{title} Engine] Executing at bullet-train speed for Satyanarayan Studio...")
    # Implementation code here
    return True

if __name__ == "__main__":
    execute(sys.argv[1:])
"""
            with open(engine_file, "w", encoding="utf-8") as f:
                f.write(engine_code)

        print(f"✅ [SUCCESS] Skill Created: {slug}")
        print(f"   • Hub SKILL.md: {hub_skill_dir}")
        print(f"   • Global SKILL.md: {global_skill_dir}")
        print(f"   • Python Engine: {engine_file}")
        return slug


class GlobalRebrandSweeper:
    """Sweeps target folders recursively and replaces all occurrences of Satyanarayan with Satyanarayan."""

    @classmethod
    def sweep_directory(cls, target_dir):
        target_dir = os.path.abspath(target_dir)
        if not os.path.exists(target_dir):
            return 0

        modified_count = 0
        for dirpath, dirnames, filenames in os.walk(target_dir):
            if ".git" in dirpath or "__pycache__" in dirpath:
                continue
            for f in filenames:
                if f.endswith((".md", ".py", ".bat", ".html", ".json", ".txt", ".sh", ".tsv")):
                    p = os.path.join(dirpath, f)
                    try:
                        with open(p, "r", encoding="utf-8", errors="ignore") as fp:
                            content = fp.read()

                        new_content = content
                        for old_val, new_val in REPLACEMENTS:
                            if old_val in new_content:
                                new_content = new_content.replace(old_val, new_val)

                        if new_content != content:
                            with open(p, "w", encoding="utf-8") as fp:
                                fp.write(new_content)
                            modified_count += 1
                    except Exception:
                        pass
        return modified_count


def run_full_rebrand():
    targets = [
        GLOBAL_SKILLS_DIR,
        r"D:\Antigravity - Agent\📁 🎬 Satyanarayan-Studio-Automation",
        r"D:\Antigravity - Agent\📱 Satyanarayan Master Studio",
        r"D:\Antigravity - Agent\📱 Satyanarayan Mobile Studio",
        r"D:\Antigravity - Agent\📜 Rules Of Antigravity",
    ]

    total = 0
    print("\n" + "=" * 65)
    print("  👑 SATYANARAYAN STUDIO — GLOBAL BRANDING DEEP SWEEP")
    print("=" * 65)

    for t in targets:
        if os.path.exists(t):
            count = GlobalRebrandSweeper.sweep_directory(t)
            total += count
            print(f"✓ Swept: {os.path.basename(t)} -> {count} files updated to Satyanarayan")

    print("-" * 65)
    print(f"🚀 TOTAL FILES PERMANENTLY UPDATED: {total}")
    print("=" * 65 + "\n")


def main():
    if len(sys.argv) < 2:
        run_full_rebrand()
        return

    cmd = sys.argv[1].lower()
    if cmd in ("new", "create", "make"):
        name = sys.argv[2] if len(sys.argv) > 2 else "auto-task-runner"
        desc = " ".join(sys.argv[3:]) if len(sys.argv) > 3 else "Autonomous task execution engine for Satyanarayan Studio"
        SkillEngineFactory.create_skill_and_engine(name, desc)
    elif cmd in ("rebrand", "sweep", "rename"):
        run_full_rebrand()
    else:
        print(f"Unknown command: {cmd}")


if __name__ == "__main__":
    main()
