#!/usr/bin/env python3
"""YouTube Title, SEO & A/B Testing Strategist.
Generates 10 high-CTR clickable titles, YouTube A/B test pairs, and search tags.
Enforces the Inviolable Thumbnail-Title Synergy Law (Zero Repetition).
"""
import argparse
import json
import re
import sys
from pathlib import Path

TITLE_TEMPLATES = [
    # Category 1: Extreme Curiosity (MrBeast / Veritasium)
    {"formula": "The {topic} Secret Nobody Tells You", "type": "Curiosity Gap", "power": 9.4},
    {"formula": "Why {topic} Is Actually a Lie", "type": "Contrarian Truth", "power": 9.2},
    {"formula": "I Tested {topic} for 30 Days (Shocking)", "type": "Personal Experiment", "power": 8.8},
    
    # Category 2: High Stakes / Fear of Missing Out (FOMO)
    {"formula": "The ₹500 Scam That Fooled 140M People", "type": "High Stakes Number", "power": 9.6},
    {"formula": "Don't Touch {topic} Until You Watch This", "type": "Urgent Warning", "power": 9.1},
    {"formula": "How {topic} Is Stealing Your Future", "type": "Psychological Alarm", "power": 8.9},

    # Category 3: The Impossible Question (Veritasium / Vox)
    {"formula": "How One Simple Trick Conquered {topic}", "type": "Docu Breakdown", "power": 9.3},
    {"formula": "The Dark Psychology of {topic} Exposed", "type": "Investigative Exposé", "power": 9.5},
    {"formula": "{topic}: The ₹10,000 Crore Illusion", "type": "Financial Mystery", "power": 9.4},
    {"formula": "What Actually Happens When You Use {topic}?", "type": "Scientific Proof", "power": 8.7}
]


def score_title(title: str, thumb_text: str = "") -> dict:
    char_len = len(title)
    words = title.split()
    word_count = len(words)

    # 1. Mobile Truncation Check (<50 chars is visible on 100% of phone screens)
    mobile_safe = char_len <= 50
    
    # 2. Thumbnail-Title Synergy (Zero Repetition Law)
    repetition_penalty = False
    repeated_words = []
    if thumb_text:
        thumb_words = set(re.findall(r"\w+", thumb_text.lower()))
        title_words = set(re.findall(r"\w+", title.lower()))
        common = thumb_words.intersection(title_words) - {"ka", "ki", "ke", "the", "a", "an", "is", "of", "in"}
        if len(common) >= 2:
            repetition_penalty = True
            repeated_words = list(common)

    # Base score
    score = 8.5
    if mobile_safe:
        score += 1.0
    else:
        score -= 1.5

    if repetition_penalty:
        score -= 2.0

    return {
        "score": round(max(1.0, min(10.0, score)), 1),
        "char_len": char_len,
        "word_count": word_count,
        "mobile_safe": mobile_safe,
        "synergy_pass": not repetition_penalty,
        "repeated_words": repeated_words
    }


def generate_seo_package(topic: str, thumb_text: str = "") -> dict:
    titles = []
    clean_topic = topic.strip()
    
    for t in TITLE_TEMPLATES:
        rendered = t["formula"].format(topic=clean_topic)
        metrics = score_title(rendered, thumb_text)
        titles.append({
            "title": rendered,
            "type": t["type"],
            "base_power": t["power"],
            "metrics": metrics
        })

    # Sort by overall score
    titles.sort(key=lambda x: (x["metrics"]["score"], x["base_power"]), reverse=True)

    # Select A/B Test Pair (Variant A: Broad Curiosity vs Variant B: High Stakes)
    variant_a = titles[0]
    variant_b = next((t for t in titles[1:] if t["type"] != variant_a["type"]), titles[1])

    # Generate 2026 High-Volume Tags
    base_slug = clean_topic.lower().replace(" ", "_")
    tags = [
        clean_topic,
        f"{clean_topic} explained",
        f"{clean_topic} documentary",
        f"{clean_topic} scam",
        f"{clean_topic} hindi",
        "satyanarayan studio",
        "case study hindi",
        "psychology tricks",
        "viral explainer"
    ]

    return {
        "topic": clean_topic,
        "thumb_text_reference": thumb_text,
        "ab_test_pack": {
            "variant_a": {
                "title": variant_a["title"],
                "strategy": f"{variant_a['type']} (Broad Reach)",
                "char_length": variant_a["metrics"]["char_len"],
                "mobile_safe": variant_a["metrics"]["mobile_safe"]
            },
            "variant_b": {
                "title": variant_b["title"],
                "strategy": f"{variant_b['type']} (High Urgency / Niche CTR)",
                "char_length": variant_b["metrics"]["char_len"],
                "mobile_safe": variant_b["metrics"]["mobile_safe"]
            }
        },
        "all_titles": titles,
        "youtube_seo_tags": tags
    }


def main():
    parser = argparse.ArgumentParser(description="YouTube Title, SEO & A/B Testing Strategist")
    parser.add_argument("topic", help="Video topic")
    parser.add_argument("--thumb-text", default="", help="Text already printed on the thumbnail")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    pkg = generate_seo_package(args.topic, args.thumb_text)

    if args.json:
        print(json.dumps(pkg, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print(f"🎯 YOUTUBE TITLE, SEO & A/B STRATEGIST: '{pkg['topic']}'")
    if args.thumb_text:
        print(f"   [Thumbnail Text Reference: \"{args.thumb_text}\"]")
    print("=" * 65)

    ab = pkg["ab_test_pack"]
    print("\n⚔️ YOUTUBE STUDIO 'TEST & COMPARE' A/B TEST PACK:")
    print(f"  • VARIANT A (Broad): \"{ab['variant_a']['title']}\"")
    print(f"    Strategy: {ab['variant_a']['strategy']} | {ab['variant_a']['char_length']} chars (Mobile Safe: {ab['variant_a']['mobile_safe']})")
    print(f"  • VARIANT B (Urgent): \"{ab['variant_b']['title']}\"")
    print(f"    Strategy: {ab['variant_b']['strategy']} | {ab['variant_b']['char_length']} chars (Mobile Safe: {ab['variant_b']['mobile_safe']})")

    print("\n🏆 TOP 5 SCORED CLICKABLE TITLES:")
    for i, t in enumerate(pkg["all_titles"][:5], 1):
        m = t["metrics"]
        synergy = "✅ Synergy Pass" if m["synergy_pass"] else f"⚠️ Repeated: {m['repeated_words']}"
        print(f"  [{i}] \"{t['title']}\"")
        print(f"      Score: {m['score']}/10 | {t['type']} | {m['char_len']} chars | {synergy}")

    print("\n🏷️ 2026 YOUTUBE SEARCH & BROWSE TAGS:")
    print("   " + ", ".join(pkg["youtube_seo_tags"]))
    print("=" * 65)


if __name__ == "__main__":
    main()
