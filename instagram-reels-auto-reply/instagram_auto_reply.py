#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""instagram_auto_reply.py
Automated Instagram Reels Comment-to-DM keyword responder and testing simulator.
"""

import argparse
import json
import os
import random
import sys
import time
from datetime import datetime

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

def load_config():
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as err:
            print(f"[!] Warning: Config parse failed: {err}")
    return {"trigger_keywords": ["LINK"], "match_mode": "contains"}

def match_keyword(comment_text, keywords, mode="contains"):
    text = comment_text.strip().upper()
    for kw in keywords:
        kw_clean = kw.strip().upper()
        if mode == "exact" and text == kw_clean:
            return kw
        elif mode == "contains" and kw_clean in text:
            return kw
    return None

def simulate_event(username="creator_user", comment_text="Please send me the LINK!"):
    cfg = load_config()
    keywords = cfg.get("trigger_keywords", ["LINK"])
    mode = cfg.get("match_mode", "contains")

    print("\n" + "="*50)
    print("⚡ INSTAGRAM COMMENT-TO-DM SIMULATOR")
    print("="*50)
    print(f"🕒 Time:    {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"👤 User:    @{username}")
    print(f"💬 Comment: \"{comment_text}\"")
    print("-" * 50)

    matched = match_keyword(comment_text, keywords, mode)
    if matched:
        print(f"🎯 Matched Trigger: [{matched}] (mode: {mode})")
        time.sleep(0.2)

        pub = cfg.get("public_reply", {})
        if pub.get("enabled", True):
            tpl = random.choice(pub.get("templates", ["Check your DM! 📩"]))
            print(f"📢 [Public Reply]: @{username} {tpl}")

        dm = cfg.get("direct_message", {})
        print(f"📩 [Instant DM Sent to @{username}]:")
        for line in dm.get("text", "Here is your link!").split("\n"):
            print(f"   {line}")
        print(f"\n✅ Status: SUCCESS (Simulated Latency: ~100ms)")
        print("="*50 + "\n")
        return True
    else:
        print(f"❌ No trigger keyword found in: \"{comment_text}\"")
        print(f"   Configured Keywords: {', '.join(keywords)}")
        print("="*50 + "\n")
        return False

def main():
    parser = argparse.ArgumentParser(description="Instagram Auto-Reply & Comment-to-DM Engine")
    parser.add_argument("--test", "-t", action="store_true", help="Run simulation test")
    parser.add_argument("--comment", "-c", type=str, default="Send me the LINK please!", help="Sample comment text")
    parser.add_argument("--user", "-u", type=str, default="reel_fan", help="Sample username")
    parser.add_argument("--info", "-i", action="store_true", help="Show configuration info")
    args = parser.parse_args()

    if args.info:
        cfg = load_config()
        print("\n🔧 Active Configuration:")
        print(f"  Service:   {cfg.get('service')}")
        print(f"  Dashboard: {cfg.get('dashboard_url')}")
        print(f"  Triggers:  {', '.join(cfg.get('trigger_keywords', []))}\n")
    else:
        simulate_event(username=args.user, comment_text=args.comment)

if __name__ == "__main__":
    main()
