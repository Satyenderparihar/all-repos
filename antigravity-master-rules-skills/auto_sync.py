#!/usr/bin/env python3
"""
Autonomous Rules & Skills Sync Engine for Satyanarayan Mobile Studio
Keeps the GitHub master repository (antigravity-master-rules-skills)
100% updated with all rules, regulations, MCP configs, plugins, and 880+ skills.

Run manually or auto-triggered via studio.py sync:
    python3 auto_sync.py
"""

import os
import sys
import json
import shutil
import subprocess
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CFG_DIR = os.path.expanduser("~/.gemini/config")

def sync_rules():
    rules_src = os.path.join(CFG_DIR, "rules")
    rules_dst = os.path.join(BASE_DIR, "rules")
    os.makedirs(rules_dst, exist_ok=True)
    user_global_gemini = os.path.expanduser("~/.gemini/GEMINI.md")
    if os.path.exists(user_global_gemini):
        shutil.copy2(user_global_gemini, os.path.join(rules_dst, "USER_GLOBAL_GEMINI.md"))
    if not os.path.exists(rules_src):
        return
    for r in os.listdir(rules_src):
        s = os.path.join(rules_src, r)
        d = os.path.join(rules_dst, r)
        shutil.copy2(s, d)

def sync_configs():
    configs_dst = os.path.join(BASE_DIR, "configs")
    os.makedirs(configs_dst, exist_ok=True)
    for c in ["mcp_config.json", "config.json", "superfast_cache.json"]:
        s = os.path.join(CFG_DIR, c)
        if os.path.exists(s):
            d = os.path.join(configs_dst, c)
            shutil.copy2(s, d)

def sync_plugins():
    plugins_src = os.path.join(CFG_DIR, "plugins")
    plugins_dst = os.path.join(BASE_DIR, "plugins")
    os.makedirs(plugins_dst, exist_ok=True)
    if not os.path.exists(plugins_src):
        return
    for pl in os.listdir(plugins_src):
        s = os.path.join(plugins_src, pl)
        d = os.path.join(plugins_dst, pl)
        if os.path.isdir(s):
            if os.path.exists(d):
                shutil.rmtree(d)
            shutil.copytree(s, d, symlinks=True)

def sync_skills():
    skills_src = os.path.join(CFG_DIR, "skills")
    standalone_dst = os.path.join(BASE_DIR, "skills", "standalone")
    os.makedirs(standalone_dst, exist_ok=True)
    if not os.path.exists(skills_src):
        return

    manifest = {}
    for sk in sorted(os.listdir(skills_src)):
        sk_path = os.path.join(skills_src, sk)
        if os.path.islink(sk_path):
            target = os.readlink(sk_path)
            manifest[sk] = {
                "type": "symlink",
                "target": target,
                "relative_target": target.replace(os.path.expanduser("~"), "~")
            }
        elif os.path.isdir(sk_path):
            d = os.path.join(standalone_dst, sk)
            if not os.path.exists(d) or (os.path.getmtime(sk_path) > os.path.getmtime(d)):
                if os.path.exists(d):
                    shutil.rmtree(d)
                shutil.copytree(sk_path, d, symlinks=True)
            manifest[sk] = {
                "type": "standalone",
                "source": f"skills/standalone/{sk}"
            }

    manifest_file = os.path.join(BASE_DIR, "skills", "skills_symlink_manifest.json")
    with open(manifest_file, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

def push_to_github():
    os.chdir(BASE_DIR)
    status = subprocess.run(["git", "status", "-s"], capture_output=True, text=True)
    if not status.stdout.strip():
        print("[✓] No changes detected. Repository is fully up-to-date.")
        return False

    print("[*] Changes detected! Committing and pushing to GitHub...")
    subprocess.run(["git", "add", "-A"])
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    subprocess.run(["git", "commit", "-m", f"chore(sync): auto-sync rules, configs & skills [{ts}]"])
    push = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
    if push.returncode == 0:
        print("[✓] Successfully pushed updates to GitHub!")
        return True
    else:
        print("[!] Git push error:", push.stderr)
        return False

def main():
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("🔄 Satyanarayan Rules & Skills Auto-Sync Engine")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("[*] Syncing Rules...")
    sync_rules()
    print("[*] Syncing Configs & MCP...")
    sync_configs()
    print("[*] Syncing Plugins...")
    sync_plugins()
    print("[*] Syncing Skills & Manifest...")
    sync_skills()
    print("[*] Checking GitHub Remote Status...")
    push_to_github()
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

if __name__ == "__main__":
    main()
