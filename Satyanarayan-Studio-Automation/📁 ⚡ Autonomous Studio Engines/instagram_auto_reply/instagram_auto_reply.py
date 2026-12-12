#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""instagram_auto_reply.py -- Repli & Instagram Auto Comment-to-DM Engine
Satyanarayan Mobile Studio - Autonomous Social Media Director.

Provides automated keyword matching, public comment replies, and instant direct messages (DMs)
for Instagram Reels, compliant with official Meta Graph API & Repli protocols.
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
        except Exception as e:
            print(f"[!] Warning: Failed to parse config.json: {e}")
    return {
        "service": "Repli / Meta Graph API",
        "app_url": "https://repli.in/app/instagram/automations",
        "automations": [
            {
                "trigger_keywords": ["LINK", "SEND", "GUIDE", "FREE", "PROMPT", "AUTO", "REPLI"],
                "match_mode": "contains",
                "public_comment_reply": {
                    "enabled": True,
                    "variants": [
                        "Check your DM! 📩 Just sent you the complete link.",
                        "Check your Inbox! 🚀 Sent the full guide to your DMs.",
                        "Done! 📩 Check your direct messages for the link."
                    ]
                },
                "direct_message": {
                    "text": "Hey! 👋 Thanks for commenting. Here is your free link: https://repli.in/app/instagram/automations"
                }
            }
        ]
    }

def match_keyword(comment_text, keywords, mode="contains"):
    text = comment_text.strip().upper()
    for kw in keywords:
        kw_clean = kw.strip().upper()
        if mode == "exact" and text == kw_clean:
            return kw
        elif mode == "contains" and kw_clean in text:
            return kw
    return None

def simulate_comment_event(username="rahul_creator", comment_text="Bhai mujhe bhi LINK bhej do please!"):
    config = load_config()
    automation = config.get("automations", [{}])[0]
    keywords = automation.get("trigger_keywords", ["LINK"])
    mode = automation.get("match_mode", "contains")
    
    print("\n" + "="*60)
    print("⚡ INSTAGRAM AUTO COMMENT-TO-DM SIMULATION (REPLI ENGINE)")
    print("="*60)
    print(f"🕒 Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"👤 Incoming User: @{username}")
    print(f"💬 User Comment:  \"{comment_text}\"")
    print("-" * 60)
    
    matched_kw = match_keyword(comment_text, keywords, mode)
    if matched_kw:
        print(f"🎯 Trigger Matched: [{matched_kw}] (Mode: {mode})")
        time.sleep(0.3)
        
        # 1. Public Comment Reply
        pub_config = automation.get("public_comment_reply", {})
        if pub_config.get("enabled", True):
            variants = pub_config.get("variants", ["Check your DM! 📩"])
            chosen_reply = random.choice(variants)
            print(f"📢 [Public Reply Posted]: @{username} {chosen_reply}")
        
        # 2. Private Direct Message (DM)
        dm_config = automation.get("direct_message", {})
        dm_text = dm_config.get("text", "Check your resource here!")
        print(f"📩 [Instant DM Sent to @{username}]:")
        print("   " + "\n   ".join(dm_text.split("\n")))
        
        buttons = dm_config.get("buttons", [])
        if buttons:
            print("\n   [Interactive CTA Buttons]:")
            for b in buttons:
                print(f"   🔘 [{b.get('title')}] ➔ {b.get('url')}")
        
        print("\n✅ Status: SUCCESS (Simulated delivery latency: 120ms)")
        print("="*60 + "\n")
        return True
    else:
        print(f"❌ No matching keyword found in: \"{comment_text}\"")
        print(f"   Configured Triggers: {', '.join(keywords)}")
        print("="*60 + "\n")
        return False

def show_info():
    config = load_config()
    print("\n" + "="*60)
    print("📱 SATYANARAYAN STUDIO -- INSTAGRAM AUTO-REPLY STATUS")
    print("="*60)
    print(f"🔧 Service:        {config.get('service')}")
    print(f"🌐 Repli Web App:  {config.get('app_url')}")
    print(f"📘 Meta Suite:     {config.get('meta_suite_url')}")
    print("\n📋 Active Automations:")
    for a in config.get("automations", []):
        print(f"  • ID: {a.get('id', 'N/A')}")
        print(f"    Triggers: {', '.join(a.get('trigger_keywords', []))}")
        print(f"    Public Reply: {'Enabled' if a.get('public_comment_reply', {}).get('enabled') else 'Disabled'}")
        print(f"    DM Template: {a.get('direct_message', {}).get('text')[:60]}...")
    print("="*60 + "\n")

def main():
    parser = argparse.ArgumentParser(description="Instagram Auto-Reply & Comment-to-DM Engine")
    parser.add_argument("--test", "-t", action="store_true", help="Run local simulation test")
    parser.add_argument("--comment", "-c", type=str, default="Send me the LINK please!", help="Sample comment text to test")
    parser.add_argument("--user", "-u", type=str, default="creator_pro", help="Sample username")
    parser.add_argument("--info", "-i", action="store_true", help="Display current setup info")
    args = parser.parse_args()

    if args.info:
        show_info()
    elif args.test or len(sys.argv) == 1:
        simulate_comment_event(username=args.user, comment_text=args.comment)
    else:
        show_info()

if __name__ == "__main__":
    main()
