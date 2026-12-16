#!/usr/bin/env python3
"""
🎭 Agency Agents Interactive Switcher & Prompt Injector
Quickly search, list, view, and activate any of the 300+ AI specialists.
"""

import os
import sys
import glob

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))

def get_all_agents():
    agents = []
    for root, dirs, files in os.walk(REPO_ROOT):
        if '.git' in root or '📁' in root or 'scripts' in root:
            continue
        rel = os.path.relpath(root, REPO_ROOT)
        if rel == '.':
            continue
        cat = rel.split('/')[0]
        for f in files:
            if f.endswith('.md') and f not in ['README.md', 'CONTRIBUTING.md', 'LICENSE']:
                path = os.path.join(root, f)
                name = f.replace(".md", "").replace(f"{cat}-", "").replace("-", " ").title()
                agents.append({"cat": cat, "file": f, "path": path, "name": name})
    return agents

def list_divisions():
    agents = get_all_agents()
    divs = sorted(list(set(a['cat'] for a in agents)))
    print(f"\n🏢 The Agency: Available Divisions ({len(divs)}):")
    print("=" * 45)
    for d in divs:
        count = sum(1 for a in agents if a['cat'] == d)
        print(f"  • {d:<20} ({count} specialists)")
    print("=" * 45)

def search_agents(query):
    agents = get_all_agents()
    q = query.lower()
    matches = [a for a in agents if q in a['name'].lower() or q in a['cat'].lower() or q in a['file'].lower()]
    print(f"\n🔍 Search Results for '{query}' ({len(matches)} found):")
    print("=" * 55)
    for i, m in enumerate(matches, 1):
        print(f"[{i:02d}] [{m['cat'].upper()}] {m['name']} ({m['file']})")
    print("=" * 55)
    return matches

def show_agent(path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        print("\n" + "="*60)
        print(f"🎭 AGENT PERSONA SPECIFICATION: {os.path.basename(path)}")
        print("="*60 + "\n")
        print(f.read())

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python agent_switcher.py [list | search <term> | view <agent_name> | count]")
        list_divisions()
        sys.exit(0)
    
    cmd = sys.argv[1].lower()
    if cmd == "list":
        list_divisions()
    elif cmd == "count":
        agents = get_all_agents()
        print(f"Total AI Specialists: {len(agents)}")
    elif cmd == "search":
        term = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
        if not term:
            print("Please provide a search term.")
        else:
            search_agents(term)
    elif cmd == "view":
        name = sys.argv[2] if len(sys.argv) > 2 else ""
        matches = search_agents(name)
        if matches:
            show_agent(matches[0]['path'])
