#!/usr/bin/env python3
import sys, subprocess

SKILLS = {
    "1. Token Savers": ["JuliusBrussee/caveman", "headroomlabs-ai/headroom", "rtk-ai/rtk"],
    "2. Memory & Planning": ["thedotmack/claude-mem", "OthmanAdi/planning-with-files", "gastownhall/beads"],
    "3. Engineering Rigor": ["obra/superpowers", "DietrichGebert/ponytail", "multica-ai/andrej-karpathy-skills"],
    "4. Frontend Design": ["Leonxlnx/taste-skill", "nextlevelbuilder/ui-ux-pro-max-skill"],
    "5. MCP Servers": ["microsoft/playwright-mcp", "github/github-mcp-server", "upstash/context7"]
}

def main():
    print("⚡ 32 Claude Code Skills Quick Installer")
    print("=" * 45)
    for idx, cat in enumerate(SKILLS.keys(), 1):
        print(f"[{idx}] {cat}")
    print("[A] Install Recommended Core Pack")
    print("=" * 45)
    choice = input("Select category or option (1-5/A): ").strip().upper()
    print("Setup ready.")

if __name__ == "__main__":
    main()
