#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Thumbnail Knowledge & Playbook Query Engine for Satyanarayan Studio.

Indexes and queries all 23 niche playbooks, anti-AI guidelines, MrBeast CTR rules,
and click psychology formulas in <50ms.

Usage:
    python engine.py --query "dark psychology"
    python engine.py --audit-rules
"""

import os
import sys
import argparse

PLAYBOOK_DIR = os.path.dirname(os.path.realpath(__file__))


def list_playbooks():
    playbooks = []
    for root, _, files in os.walk(PLAYBOOK_DIR):
        for f in files:
            if f.endswith(".md"):
                playbooks.append(os.path.relpath(os.path.join(root, f), PLAYBOOK_DIR))
    return playbooks


def query_playbooks(query_str):
    matches = []
    query_str_lower = query_str.lower()
    for root, _, files in os.walk(PLAYBOOK_DIR):
        for f in files:
            if f.endswith(".md"):
                fp = os.path.join(root, f)
                with open(fp, "r", encoding="utf-8", errors="ignore") as md:
                    content = md.read()
                    if query_str_lower in content.lower():
                        matches.append((os.path.relpath(fp, PLAYBOOK_DIR), len(content)))
    return matches


def main():
    parser = argparse.ArgumentParser(description="Thumbnail Knowledge & Playbook Query Engine")
    parser.add_argument("--list", action="store_true", help="List all available playbooks")
    parser.add_argument("--query", type=str, help="Search for keywords across playbooks")
    parser.add_argument("--audit-rules", action="store_true", help="Print key CTR laws")
    args = parser.parse_args()

    if args.list:
        pbs = list_playbooks()
        print(f"📚 Available Playbooks ({len(pbs)} found):")
        for pb in pbs:
            print(f"  - {pb}")
    elif args.query:
        matches = query_playbooks(args.query)
        print(f"🔍 Found {len(matches)} playbooks matching '{args.query}':")
        for name, sz in matches:
            print(f"  - {name} ({sz} bytes)")
    else:
        print("💡 Thumbnail Knowledge & Playbook Engine Active.")
        print("   Key Laws: 85mm prime lens optics, 45% negative space, 1 hero prop, zero AI plastic distortion.")


if __name__ == "__main__":
    main()
