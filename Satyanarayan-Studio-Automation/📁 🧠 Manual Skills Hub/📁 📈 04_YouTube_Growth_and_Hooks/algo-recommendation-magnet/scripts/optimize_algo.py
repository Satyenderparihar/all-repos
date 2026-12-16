#!/usr/bin/env python3
"""
scripts/optimize_algo.py — YouTube Browse & Suggested Feed Algorithm Optimizer
Part of Satyanarayan Studio: algo-recommendation-magnet

Optimizes titles, semantic keyword clusters, first 30-second retention curves,
and binge-watch cliffhangers to trigger YouTube's Browse and Suggested recommendation neural nets.
"""

import os
import sys
import json
import argparse

DEAD_GREETINGS = [
    "namaste", "namaskar", "hello", "welcome", "swagat", "aaj hum baat karenge",
    "today we are going to", "in this video", "dosto swagat hai", "hi guys"
]

def audit_opening_hook(first_lines):
    combined = " ".join(first_lines).lower()
    flags = []
    for dg in DEAD_GREETINGS:
        if dg in combined:
            flags.append(f"Contains dead intro greeting '{dg}' — triggers up to 35% immediate drop-off!")
            
    is_direct_hook = not flags and len(first_lines) > 0
    return {
        "is_instant_attack": is_direct_hook,
        "warnings": flags,
        "advice": "Audio Sample 0 must be the first consonant of the core mystery/premise. Zero greetings."
    }

def generate_algo_package(topic, competitor_target="", script_sample=""):
    # 1. Dual Title Strategy
    browse_title = f"{topic}: वो सच जो 99% लोग नहीं जानते"
    if len(browse_title) > 52:
        browse_title = f"{topic}: सबसे बड़ा सच"
        
    suggested_title = f"{topic} (The Untold Truth Revealed)"
    
    # 2. Semantic Entity Cluster (YouTube Neural Net Tags)
    entities = [
        topic,
        f"{topic} explained",
        f"{topic} truth",
        f"{topic} in hindi",
        "dark psychology",
        "documentary explainer",
        "mindset shift",
        "vox documentary style"
    ]
    if competitor_target:
        entities.append(f"inspired by {competitor_target}")
        
    # 3. High-Conversion SEO Description & Chapters
    description = (
        f"इस वीडियो में हम {topic} के उस छिपे हुए सच का पर्दाफाश करेंगे जो इंसानी दिमाग और सिस्टम को चलाता है।\n\n"
        f"📌 TIMESTAMPS:\n"
        f"00:00 - The Hidden Reality\n"
        f"00:45 - The Psychological Mechanism\n"
        f"01:30 - The Unspoken Truth\n"
        f"02:15 - What You Must Do Now\n\n"
        f"🔍 RELEVANT TOPICS:\n"
        f"#{topic.replace(' ', '')} #SatyanarayanStudio #Documentary #Psychology #Truth"
    )
    
    # 4. Session Watch-Time Cliffhanger (Binge Bridge)
    binge_bridge = (
        f"लेकिन {topic} तो सिर्फ शुरुआत थी... असली खेल तब शुरू होता है जब आप इस दूसरी गलती को देखते हैं... "
        f"(स्क्रीन पर दिख रहे इस अगले वीडियो पर तुरंत क्लिक कीजिए और पूरा सच समझिए!)"
    )
    
    # 5. Opening audit
    lines = script_sample.split("\n")[:3] if script_sample else []
    hook_audit = audit_opening_hook(lines)
    
    return {
        "topic": topic,
        "browse_feed_title": browse_title,
        "browse_title_chars": len(browse_title),
        "suggested_feed_title": suggested_title,
        "hook_audit": hook_audit,
        "semantic_entities": entities,
        "optimized_description": description,
        "binge_cliffhanger_script": binge_bridge
    }

def print_algo_report(pkg):
    print("\n" + "=" * 68)
    print("  🧲 ALGO RECOMMENDATION MAGNET // BROWSE & SUGGESTED OPTIMIZER")
    print("=" * 68)
    print(f"  • Master Topic:        {pkg['topic']}")
    print(f"  • Browse Feed Title:   {pkg['browse_feed_title']} ({pkg['browse_title_chars']} chars - Mobile Safe)")
    print(f"  • Suggested Feed Title: {pkg['suggested_feed_title']}")
    print("-" * 68)
    print("  🎯 ALGORITHM CO-VIEWING TAGS (LSI ENTITIES):")
    print("    " + ", ".join(pkg['semantic_entities']))
    print("-" * 68)
    print("  ⚡ FIRST 30-SECOND RETENTION AUDIT:")
    if pkg['hook_audit']['is_instant_attack']:
        print("    ✅ Flawless Attack Hook: Zero dead greetings, instant spoken engagement!")
    else:
        for w in pkg['hook_audit']['warnings']:
            print(f"    ⚠️ {w}")
    print("-" * 68)
    print("  🔁 BINGE CLIFFHANGER (SESSION WATCH-TIME MULTIPLIER):")
    print(f"    \"{pkg['binge_cliffhanger_script']}\"")
    print("=" * 68 + "\n")

def main():
    parser = argparse.ArgumentParser(description="YouTube Browse & Suggested Algorithm Optimizer")
    parser.add_argument("--topic", "-t", required=True, help="Video topic")
    parser.add_argument("--competitor", "-c", default="", help="Target competitor channel or video to siphon")
    parser.add_argument("--script", "-s", default="", help="Opening script lines to audit")
    parser.add_argument("--output", "-o", help="Optional output JSON path")
    args = parser.parse_args()
    
    pkg = generate_algo_package(args.topic, competitor_target=args.competitor, script_sample=args.script)
    
    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(pkg, f, indent=2, ensure_ascii=False)
            
    print_algo_report(pkg)

if __name__ == "__main__":
    main()
