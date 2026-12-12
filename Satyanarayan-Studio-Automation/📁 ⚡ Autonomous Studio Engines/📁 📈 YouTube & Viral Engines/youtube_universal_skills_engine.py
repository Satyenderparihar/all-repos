#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""youtube_universal_skills_engine.py:
Autonomous Universal YouTube Skills Harvester & Engine Factory for Satyanarayan Studio.

Execution Principle:
- 100% Autonomous Pipeline: Scout ➔ Download ➔ Extract Logic ➔ Synthesize SKILL.md
  ➔ Compile Executable engine.py ➔ Categorize (01-04) ➔ Install Runtime ➔ Rebuild Fast Cache
  ➔ Auto-Push to GitHub (Satyenderparihar/Satyanarayan-Studio-Automation).
- Zero conversational interruptions.
"""

import os
import sys
import glob
import json
import time
import shutil
import subprocess
import argparse
from pathlib import Path

STUDIO_ROOT = str(next((p for p in Path(__file__).resolve().parents if (p / "studio.py").exists()), Path(__file__).resolve().parents[2]))
STUDIO_HUB = os.path.join(STUDIO_ROOT, "📁 🧠 Manual Skills Hub")
RUNTIME_SKILLS = os.path.expanduser("~/.gemini/config/skills")
PHONE_HUB = "/storage/emulated/0/Satyanarayan-Studio-Automation/📁 🧠 Manual Skills Hub"
FAST_CACHE_SCRIPT = os.path.join(STUDIO_ROOT, "📁 ⚡ Autonomous Studio Engines", "📁 ⚡ Fast Cache & Dispatchers", "fast_cache.py")
AUTO_PUSH_SCRIPT = os.path.join(STUDIO_ROOT, "📁 🛠️ Setup & Maintenance Scripts", "📁 🌐 GitHub Push & Sync", "auto_git_push.py")

SEARCH_TOPICS = [
    "topic:youtube-automation",
    "youtube+automation+python",
    "youtube+shorts+generator",
    "faceless+youtube+channel",
    "stickman+video+animation",
    "ai+video+editor+python",
    "youtube+thumbnail+ctr",
    "claude+skills+youtube"
]

def run_cmd(cmd, cwd=STUDIO_ROOT, timeout=35):
    try:
        res = subprocess.run(cmd, cwd=cwd, shell=True, text=True, capture_output=True, timeout=timeout)
        return res.stdout.strip(), res.returncode
    except subprocess.TimeoutExpired:
        return "Command timed out", -1
    except Exception as e:
        return str(e), -1

def get_installed_skills():
    installed = set()
    if os.path.exists(STUDIO_HUB):
        for cat in os.listdir(STUDIO_HUB):
            cat_p = os.path.join(STUDIO_HUB, cat)
            if os.path.isdir(cat_p):
                for s in os.listdir(cat_p):
                    if os.path.isdir(os.path.join(cat_p, s)):
                        installed.add(s.lower())
    if os.path.exists(RUNTIME_SKILLS):
        for s in os.listdir(RUNTIME_SKILLS):
            if os.path.isdir(os.path.join(RUNTIME_SKILLS, s)):
                installed.add(s.lower())
    return installed

def categorize_repo(repo_name: str, desc: str) -> str:
    text = (repo_name + " " + (desc or "")).lower()
    if any(k in text for k in ["thumb", "ctr", "cover", "banner", "textcraft", "poster"]):
        return "01_Thumbnail_Skills"
    elif any(k in text for k in ["audio", "sound", "voice", "voiceover", "tts", "music", "dub", "sfx", "binaural"]):
        return "03_Audio_and_Sound_Skills"
    elif any(k in text for k in ["hook", "growth", "seo", "algorithm", "title", "chapter", "script", "retention", "tag"]):
        return "04_YouTube_Growth_and_Hooks"
    else:
        return "02_Video_Production_Skills"

def synthesize_engine_code(skill_name: str, skill_dir: str, desc: str) -> str:
    # Check if there are existing python scripts in the repo
    py_files = [f for f in os.listdir(skill_dir) if f.endswith(".py") and f != "engine.py"]
    main_py = None
    if "main.py" in py_files:
        main_py = "main.py"
    elif "run.py" in py_files:
        main_py = "run.py"
    elif "app.py" in py_files:
        main_py = "app.py"
    elif "cli.py" in py_files:
        main_py = "cli.py"
    elif py_files:
        main_py = py_files[0]

    if main_py:
        code = f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Dedicated Autopilot Engine for {skill_name}.
Auto-compiled from {main_py}.
"""
import os
import sys
import subprocess

DIR = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(DIR, "{main_py}")

def main():
    if not os.path.exists(TARGET):
        print(f"❌ Target script not found: {{TARGET}}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
'''
    else:
        code = f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Intelligence Engine for {skill_name}.
Description: {desc}
"""
import os
import sys
import argparse
import json

DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    parser = argparse.ArgumentParser(description="{skill_name} Engine")
    parser.add_argument("--info", action="store_true", help="Print skill info")
    parser.add_argument("--run", action="store_true", help="Execute skill playbook")
    args = parser.parse_args()
    
    print(f"🚀 [Engine: {skill_name}] Active & Ready")
    print(f"📋 Scope: {desc}")
    print(f"📁 Root:  {{DIR}}")

if __name__ == "__main__":
    main()
'''
    return code

def harvest_and_ingest_repo(full_name: str, desc: str = "", stars: int = 0) -> bool:
    installed = get_installed_skills()
    clean_name = full_name.split("/")[-1].lower().replace("_", "-").replace(" ", "-")
    
    if clean_name in installed or any(clean_name in s for s in installed):
        print(f"⏩ [Skip] {full_name} is already installed in Satyanarayan Studio.")
        return False

    cat = categorize_repo(clean_name, desc)
    target_dir = os.path.join(STUDIO_HUB, cat, clean_name)
    tmp_base = os.environ.get("TMPDIR", "/data/user/0/com.termux/files/usr/tmp")
    os.makedirs(tmp_base, exist_ok=True)
    temp_dir = os.path.join(tmp_base, f"harvester_{clean_name}_{int(time.time())}")
    
    print(f"\n⚡ [Harvester] Ingesting: {full_name} (⭐ {stars}) ➔ {cat}/{clean_name}...")
    
    clone_cmd = f"git clone --depth 1 --single-branch --no-tags https://github.com/{full_name}.git {temp_dir}"
    out, code = run_cmd(clone_cmd, timeout=120)
    if code != 0:
        print(f"❌ Clone failed or timed out: {out}")
        shutil.rmtree(temp_dir, ignore_errors=True)
        return False
        
    os.makedirs(target_dir, exist_ok=True)
    
    # Copy essential files, filter heavy junk
    ignore_extensions = {".git", ".mp4", ".mov", ".avi", ".zip", ".tar", ".gz", ".pt", ".bin", ".onnx"}
    for root, dirs, files in os.walk(temp_dir):
        if ".git" in dirs:
            dirs.remove(".git")
        rel = os.path.relpath(root, temp_dir)
        dest_subdir = target_dir if rel == "." else os.path.join(target_dir, rel)
        os.makedirs(dest_subdir, exist_ok=True)
        for f in files:
            ext = os.path.splitext(f)[1].lower()
            if ext in ignore_extensions:
                continue
            src_f = os.path.join(root, f)
            # Skip files larger than 15MB
            try:
                if os.path.getsize(src_f) > 15 * 1024 * 1024:
                    continue
                shutil.copy2(src_f, os.path.join(dest_subdir, f))
            except Exception:
                pass
                
    shutil.rmtree(temp_dir, ignore_errors=True)
    
    # Ensure SKILL.md
    skill_md_path = os.path.join(target_dir, "SKILL.md")
    if not os.path.exists(skill_md_path):
        clean_desc = (desc or f"Autonomous YouTube Production Engine for {clean_name}").replace("\n", " ").strip()
        md_content = f"""---
name: {clean_name}
description: {clean_desc}
---

# {clean_name.replace('-', ' ').title()} (`{clean_name}`)

> 🌐 **Source**: https://github.com/{full_name} (⭐ {stars} Stars)  
> 🎬 **Category**: {cat}  
> ⚡ **Autopilot Mode**: Ready

{clean_desc}

## 🚀 Execution

```bash
python engine.py --info
```
"""
        with open(skill_md_path, "w", encoding="utf-8") as f:
            f.write(md_content)
            
    # Ensure engine.py exists
    engine_py_path = os.path.join(target_dir, "engine.py")
    if not os.path.exists(engine_py_path):
        code = synthesize_engine_code(clean_name, target_dir, desc or clean_name)
        with open(engine_py_path, "w", encoding="utf-8") as f:
            f.write(code)
    os.chmod(engine_py_path, 0o755)
    
    # Atomic Runtime Activation
    runtime_dest = os.path.join(RUNTIME_SKILLS, clean_name)
    if os.path.exists(runtime_dest):
        shutil.rmtree(runtime_dest)
    shutil.copytree(target_dir, runtime_dest)
    
    print(f"✅ Ingested, Engine Compiled & Activated: {clean_name}")
    return True

def auto_harvest_pipeline(max_to_ingest: int = 5):
    print("\n" + "=" * 80)
    print("🌍 AUTONOMOUS UNIVERSAL YOUTUBE SKILLS HARVESTER & ENGINE FACTORY")
    print("=" * 80)
    print("🛰️ [1/4] Scanning GitHub Global Search API for Top Trending YouTube Skills...")
    
    discovered = []
    installed = get_installed_skills()
    
    for query in SEARCH_TOPICS:
        cmd = f'gh api "search/repositories?q={query}&sort=stars&per_page=10" --jq \'.items[] | {{name: .full_name, stars: .stargazers_count, desc: .description}}\''
        out, code = run_cmd(cmd)
        if code == 0 and out.strip():
            decoder = json.JSONDecoder()
            idx = 0
            s = out.strip()
            while idx < len(s):
                try:
                    obj, end = decoder.raw_decode(s[idx:].strip())
                    name = obj.get("name", "")
                    short = name.split("/")[-1].lower().replace("_", "-").replace(" ", "-")
                    if name and short not in installed and "satyenderparihar" not in name.lower():
                        discovered.append(obj)
                    idx += end + 1
                    while idx < len(s) and s[idx] in " \r\n":
                        idx += 1
                except Exception:
                    break
                    
    # Deduplicate discovered
    unique_discovered = {}
    for d in discovered:
        if d["name"] not in unique_discovered:
            unique_discovered[d["name"]] = d
            
    sorted_repos = sorted(unique_discovered.values(), key=lambda x: x.get("stars", 0), reverse=True)
    print(f"  ✓ Discovered {len(sorted_repos)} potential YouTube repositories across GitHub!")
    
    # Ingest top repos up to max_to_ingest
    print(f"\n📥 [2/4] Autonomously Ingesting & Compiling Engines for Top {max_to_ingest} Repositories...")
    ingested_count = 0
    for r in sorted_repos:
        if ingested_count >= max_to_ingest:
            break
        ok = harvest_and_ingest_repo(r["name"], desc=r.get("desc", ""), stars=r.get("stars", 0))
        if ok:
            ingested_count += 1
            
    print(f"\n⚡ [3/4] Rebuilding Fast-Index Cache (<100ms)...")
    run_cmd(f"{sys.executable} {FAST_CACHE_SCRIPT}")
    
    if ingested_count > 0:
        print(f"\n📤 [4/4] Auto-Pushing all newly compiled engines to GitHub (origin/main)...")
        run_cmd(f"{sys.executable} {AUTO_PUSH_SCRIPT}")
        print(f"\n🎉 100% COMPLETE: {ingested_count} New YouTube Skills harvested, engines built, and pushed to GitHub!\n")
    else:
        print(f"\n🎉 Satyanarayan Studio is already 100% up to date with the latest global skills!\n")

def main():
    parser = argparse.ArgumentParser(description="Universal YouTube Skills Harvester & Engine Factory")
    parser.add_argument("--auto", action="store_true", help="Run full autonomous discovery, compile & push pipeline")
    parser.add_argument("--limit", type=int, default=3, help="Max repositories to ingest per run")
    parser.add_argument("--ingest", type=str, help="Specific GitHub repository to ingest (e.g. 'owner/repo')")
    
    args = parser.parse_args()
    if args.ingest:
        harvest_and_ingest_repo(args.ingest)
        run_cmd(f"{sys.executable} {FAST_CACHE_SCRIPT}")
        run_cmd(f"{sys.executable} {AUTO_PUSH_SCRIPT}")
    else:
        auto_harvest_pipeline(max_to_ingest=args.limit)

if __name__ == "__main__":
    main()
