#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""youtube_global_skills_radar.py — Global YouTube Skills, Repos & Algorithm Radar for Satyanarayan Studio.

Continuously scans GitHub, community repositories, and open web registries for:
- New YouTube production, scripting, thumbnail, retention, and SEO skills.
- Trending video automation tools and agent playbooks.
- Discovered SKILL.md packages worldwide.

Provides:
1. Daily intelligence report of newly discovered YouTube skills.
2. 1-click (or auto-mode) ingestion into Satyanarayan Studio's 4 categorized suites.
3. Automatic compilation into high-speed Python engines (engine.py).
4. Auto-commit & push to GitHub (Satyenderparihar/Satyanarayan-Studio-Automation).

Usage:
    python youtube_global_skills_radar.py --scan               # Live global search & report
    python youtube_global_skills_radar.py --ingest <repo/url>  # Ingest & auto-compile engine
    python youtube_global_skills_radar.py --digest             # Generate daily radar summary
"""

import os
import sys
import json
import time
import subprocess
import shutil

from pathlib import Path
STUDIO_ROOT = str(next((p for p in Path(__file__).resolve().parents if (p / "studio.py").exists()), Path(__file__).resolve().parents[3]))
STUDIO_HUB = os.path.join(STUDIO_ROOT, "📁 🧠 Manual Skills Hub")
CACHE_FILE = os.path.join(STUDIO_ROOT, "📁 ⚡ Autonomous Studio Engines", "📁 📈 YouTube & Viral Engines", "youtube_skills_radar_cache.json")

SEARCH_QUERIES = [
    "youtube+automation+skills+language:python",
    "faceless+youtube+skills",
    "youtube+agent+skill",
    "youtube+retention+thumbnails+skills",
    "claude+skills+youtube",
    "ai+video+production+skills"
]


def run_cmd(cmd, cwd=STUDIO_ROOT):
    res = subprocess.run(cmd, cwd=cwd, shell=True, text=True, capture_output=True)
    return res.stdout.strip(), res.returncode


def get_installed_skills():
    """Get set of skill names currently installed in Satyanarayan Studio."""
    installed = set()
    if os.path.exists(STUDIO_HUB):
        for cat in os.listdir(STUDIO_HUB):
            cat_dir = os.path.join(STUDIO_HUB, cat)
            if os.path.isdir(cat_dir):
                for s in os.listdir(cat_dir):
                    if os.path.isdir(os.path.join(cat_dir, s)):
                        installed.add(s.lower())
    return installed


def get_user_repos():
    """Get list of user's already owned repositories."""
    out, code = run_cmd("gh repo list Satyenderparihar --limit 100 --json name --jq '.[].name'")
    if code == 0:
        return set(line.strip().lower() for line in out.splitlines() if line.strip())
    return set()


def scan_global_youtube_skills(limit_per_query=6):
    """Scan GitHub for new YouTube automation and skill repositories."""
    print("🛰️ [Radar] Scanning global GitHub ecosystem for YouTube skills & repos...")
    found_repos = {}
    installed_skills = get_installed_skills()
    user_repos = get_user_repos()

    for query in SEARCH_QUERIES:
        cmd = f'gh api "search/repositories?q={query}&sort=updated&per_page={limit_per_query}" --jq \'.items[] | {{name: .full_name, desc: .description, stars: .stargazers_count, url: .html_url, updated: .updated_at}}\''
        out, code = run_cmd(cmd)
        if code == 0 and out.strip():
            # gh api outputs multiple JSON objects concatenated
            decoder = json.JSONDecoder()
            idx = 0
            s = out.strip()
            while idx < len(s):
                try:
                    obj, end = decoder.raw_decode(s[idx:].strip())
                    repo_name = obj.get("name", "")
                    short_name = repo_name.split("/")[-1].lower()
                    if repo_name and short_name not in user_repos:
                        # Categorize repository
                        desc = (obj.get("desc") or "").lower()
                        cat = "02_Video_Production_Skills"
                        if any(k in desc or k in short_name for k in ["thumb", "ctr", "cover"]):
                            cat = "01_Thumbnail_Skills"
                        elif any(k in desc or k in short_name for k in ["audio", "sound", "voice", "music", "dub"]):
                            cat = "03_Audio_and_Sound_Skills"
                        elif any(k in desc or k in short_name for k in ["hook", "growth", "seo", "algorithm", "title", "chapter"]):
                            cat = "04_YouTube_Growth_and_Hooks"

                        obj["suggested_category"] = cat
                        obj["is_already_installed"] = short_name in installed_skills
                        found_repos[repo_name] = obj
                    idx += end + 1
                    while idx < len(s) and s[idx] in " \r\n":
                        idx += 1
                except Exception:
                    break

    # Save radar cache
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(found_repos, f, indent=2)

    return list(found_repos.values())


def ingest_repository(repo_identifier, target_category=None):
    """Clone, extract skills/scripts, compile engines, and push to GitHub."""
    print(f"📥 [Radar Ingest] Ingesting repository: {repo_identifier}...")
    temp_dir = f"/tmp/radar_ingest_{int(time.time())}"
    clone_url = repo_identifier if repo_identifier.startswith("http") else f"https://github.com/{repo_identifier}.git"
    
    out, code = run_cmd(f"git clone --depth 1 {clone_url} {temp_dir}")
    if code != 0:
        print(f"❌ Failed to clone: {out}")
        return False

    repo_basename = os.path.basename(repo_identifier).replace(".git", "").lower()
    
    # Determine category if not specified
    if not target_category:
        target_category = "02_Video_Production_Skills"
        if any(k in repo_basename for k in ["thumb", "ctr", "cover"]):
            target_category = "01_Thumbnail_Skills"
        elif any(k in repo_basename for k in ["audio", "sound", "voice"]):
            target_category = "03_Audio_and_Sound_Skills"
        elif any(k in repo_basename for k in ["hook", "growth", "title", "seo"]):
            target_category = "04_YouTube_Growth_and_Hooks"

    dest_skill_dir = os.path.join(STUDIO_HUB, target_category, repo_basename)
    os.makedirs(dest_skill_dir, exist_ok=True)

    # Copy files (excluding .git)
    for item in os.listdir(temp_dir):
        if item == ".git":
            continue
        s = os.path.join(temp_dir, item)
        d = os.path.join(dest_skill_dir, item)
        if os.path.isdir(s):
            if os.path.exists(d):
                shutil.rmtree(d)
            shutil.copytree(s, d)
        else:
            shutil.copy2(s, d)

    # Clean up temp
    shutil.rmtree(temp_dir, ignore_errors=True)

    # Ensure SKILL.md exists
    skill_md = os.path.join(dest_skill_dir, "SKILL.md")
    if not os.path.exists(skill_md):
        with open(skill_md, "w", encoding="utf-8") as f:
            f.write(f"---\nname: {repo_basename}\ndescription: Auto-ingested YouTube Skill from {repo_identifier}\n---\n# {repo_basename}\n")

    print(f"✅ Ingested into: {dest_skill_dir}")

    # Compile engine & sync
    compiler_path = os.path.join(STUDIO_ROOT, "universal_engine_compiler.py")
    if os.path.exists(compiler_path):
        run_cmd(f"{sys.executable} {compiler_path}")

    return True


def print_radar_report(repos):
    """Print clean radar findings in formatted terminal output."""
    new_repos = [r for r in repos if not r.get("is_already_installed")]
    print("\n" + "=" * 70)
    print(f"🛰️ GLOBAL YOUTUBE SKILLS RADAR: DISCOVERED {len(new_repos)} NEW REPOSITORIES")
    print("=" * 70)
    for i, r in enumerate(new_repos[:12], 1):
        print(f"[{i}] {r['name']} (⭐ {r['stars']})")
        print(f"    Category: {r['suggested_category']}")
        print(f"    Description: {r.get('desc') or 'No description'}")
        print(f"    URL: {r['url']}")
        print("-" * 70)
    print("💡 To ingest any repository into Satyanarayan Studio:")
    print("   python youtube_global_skills_radar.py --ingest <owner/repo>")
    print("=" * 70)


def main():
    if "--ingest" in sys.argv:
        idx = sys.argv.index("--ingest")
        if idx + 1 < len(sys.argv):
            repo = sys.argv[idx + 1]
            ingest_repository(repo)
    else:
        repos = scan_global_youtube_skills()
        print_radar_report(repos)


if __name__ == "__main__":
    main()
