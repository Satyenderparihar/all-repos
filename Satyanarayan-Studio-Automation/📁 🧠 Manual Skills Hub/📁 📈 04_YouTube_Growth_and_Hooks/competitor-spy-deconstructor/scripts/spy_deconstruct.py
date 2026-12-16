#!/usr/bin/env python3
"""
scripts/spy_deconstruct.py — Competitor Viral Formula & Pacing Deconstructor
Part of Satyanarayan Studio: competitor-spy-deconstructor

Reverse-engineers competitor videos, analyzes viral hook formulas, identifies blind spots,
and generates a 10x Outranking Master Blueprint to siphon browse and suggested traffic.
"""

import os
import sys
import json
import re
import argparse

POWER_WORDS_MAP = {
    "curiosity": ["रहस्य", "सच", "झूठ", "सीक्रेट", "गुप्त", "secret", "truth", "hidden", "exposed", "mystery", "trap"],
    "urgency": ["तुरंत", "अभी", "ख़तरा", "गलती", "never", "stop", "danger", "warning", "ruined", "mistake"],
    "high_stakes": ["अरबपति", "बर्बाद", "करोड़", "लाख", "system", "billionaire", "scam", "conspiracy", "rigged", "collapse"],
    "psychology": ["दिमाग", "भ्रम", "वहम", "आदत", "mind", "brain", "placebo", "illusion", "psychology", "dopamine", "hacked"]
}

def analyze_hook_formula(title, text=""):
    combined = (title + " " + text).lower()
    detected_frameworks = []
    
    if any(w in combined for w in ["why", "क्यों", "क्यो", "reason"]):
        detected_frameworks.append({
            "type": "Curiosity Explanation",
            "mechanic": "Explains a counter-intuitive mystery; viewers watch to understand why.",
            "strength": "High Watch-Time"
        })
    if any(w in combined for w in ["how", "कैसे", "secret", "तरीका"]):
        detected_frameworks.append({
            "type": "Insider Mechanism",
            "mechanic": "Reveals an insider trick; viewers watch for actionable knowledge.",
            "strength": "High Share Rate"
        })
    if any(w in combined for w in ["trap", "scam", "धोखा", "जाल", "scandal", "lie", "झूठ"]):
        detected_frameworks.append({
            "type": "Exposé & Betrayal",
            "mechanic": "Evokes indignation and injustice; highest CTR driver on YouTube.",
            "strength": "Maximum CTR"
        })
    if not detected_frameworks:
        detected_frameworks.append({
            "type": "Direct Statement Hook",
            "mechanic": "Bold assertion challenging status quo.",
            "strength": "Moderate"
        })
        
    return detected_frameworks

def extract_power_keywords(text):
    words = re.findall(r'\b\w+\b', text.lower())
    found_keywords = {}
    for cat, kws in POWER_WORDS_MAP.items():
        matched = [w for w in words if w in kws or any(k in w for k in kws)]
        if matched:
            found_keywords[cat] = list(set(matched))
    return found_keywords

def generate_outranking_blueprint(competitor_title, our_topic, notes=""):
    hook_analysis = analyze_hook_formula(competitor_title, notes)
    keywords = extract_power_keywords(competitor_title + " " + notes)
    
    # Formulate 10x Differentiated Angles
    angles = [
        {
            "hook_name": "The Counter-Intuitive Revelation",
            "headline": f"{our_topic}: वो कड़वा सच जो 99% लोग कभी स्वीकार नहीं करेंगे",
            "differentiation": "Instead of general history, attack the viewer's subconscious belief directly.",
            "visual_style": "Vox tactile waxy paper + forensic evidence callouts"
        },
        {
            "hook_name": "The Crime Dossier / Exposé",
            "headline": f"CASE FILE: {our_topic} और इंसानी दिमाग का सबसे बड़ा स्कैम",
            "differentiation": "Frame as a classified investigation with redaction bars and stamp slams.",
            "visual_style": "Noir documentary with 2.5D isometric evidence cards"
        },
        {
            "hook_name": "The Actionable Mind Hack",
            "headline": f"{our_topic}: बस 30 सेकंड में अपने दिमाग का कंट्रोल वापस लो",
            "differentiation": "Add clear utility and practical neuroscience to outclass competitor's dry theory.",
            "visual_style": "Modern sticker hybrid with dynamic animated progress counters"
        }
    ]
    
    # Recommended Pacing to Outrank
    pacing_strategy = {
        "visual_refresh_target": "Every 1.1s - 1.4s (competitor typically lingers at 2.5s+)",
        "hook_window": "00:00 - 00:04s (Zero intro logos, instant spoken attack frame)",
        "signature_hero_beat": "At 65% runtime: Reveal the 'Placebo Trap' / core climax mechanism",
        "audio_tactile_density": "Tactile Foley hit on every keyword, ducked music bed at -14 LUFS"
    }
    
    return {
        "competitor_analyzed": competitor_title,
        "target_topic": our_topic,
        "competitor_hook_frameworks": hook_analysis,
        "detected_power_keywords": keywords,
        "pacing_strategy": pacing_strategy,
        "outranking_angles": angles
    }

def print_blueprint(report):
    print("\n" + "=" * 68)
    print("  🕵️ COMPETITOR SPY DECONSTRUCTOR // 10X OUTRANKING BLUEPRINT")
    print("=" * 68)
    print(f"  • Competitor Subject: {report['competitor_analyzed']}")
    print(f"  • Target Studio Topic: {report['target_topic']}")
    print("-" * 68)
    print("  🔍 HOOK PSYCHOLOGY ANATOMY:")
    for h in report["competitor_hook_frameworks"]:
        print(f"    - Framework: [{h['type']}] ({h['strength']})")
        print(f"      Mechanism: {h['mechanic']}")
    print("-" * 68)
    print("  ⚡ PACING SUPERIORITY (HOW TO CRUSH THEM IN WATCH TIME):")
    for k, v in report["pacing_strategy"].items():
        print(f"    • {k.replace('_', ' ').title()}: {v}")
    print("-" * 68)
    print("  🚀 3 WINNING OUTRANKING ANGLES:")
    for i, a in enumerate(report["outranking_angles"], 1):
        print(f"    [{i}] {a['hook_name'].upper()}")
        print(f"        Suggested Title: {a['headline']}")
        print(f"        Differentiation: {a['differentiation']}")
        print(f"        Recommended Visual: {a['visual_style']}")
    print("=" * 68 + "\n")

def main():
    parser = argparse.ArgumentParser(description="Competitor Viral Video Formula Deconstructor")
    parser.add_argument("--competitor", "-c", required=True, help="Competitor video title or topic")
    parser.add_argument("--topic", "-t", required=True, help="Your target video topic")
    parser.add_argument("--notes", "-n", default="", help="Optional notes or competitor transcript snippets")
    parser.add_argument("--output", "-o", help="Optional output JSON path")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()
    
    blueprint = generate_outranking_blueprint(args.competitor, args.topic, args.notes)
    
    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(blueprint, f, indent=2, ensure_ascii=False)
            
    if args.json:
        print(json.dumps(blueprint, indent=2, ensure_ascii=False))
    else:
        print_blueprint(blueprint)

if __name__ == "__main__":
    main()
