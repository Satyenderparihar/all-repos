#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Autopilot Engine for viral-thumbnail-master.
v7. Also makes 9:16 reel/Shorts covers from the user's photo (waist crop, cinematic blur, head glow, object in hand, yellow keyword). Makes the best AND most unique high-CTR YouTube thumbnails, titles and hooks (MrBeast-style fundamentals plus a uniqueness engine: niche cliche ban list, 13 idea-forcing moves, varied expressions, anti-AI-look polish, Unique Score, Hinglish/India levers), for every video type including gaming, finance, vlog, news, food, fitness, education and Shorts. Use whenever the user asks for a thumbnail, thumbnail idea, thumbnail bana/banao, clickable title, video packaging, viral hook, CTR fix, or says their thumbnails are plain screenshots. Gives SHORT simple AI prompts (40-60 words), the best thumbnail text, and a Viral Chance score per variant using a 2026 trending checklist. Works with the user's own photo and Hindi or Hinglish text. The user may write in Hinglish; reply in the same language.
"""
import os, sys, subprocess

TARGET_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts/textcraft.py")

def main():
    if not os.path.exists(TARGET_SCRIPT):
        print(f"❌ Target script not found: {TARGET_SCRIPT}")
        sys.exit(1)
    res = subprocess.run([sys.executable, TARGET_SCRIPT, *sys.argv[1:]])
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()
