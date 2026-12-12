#!/usr/bin/env python3
"""Community Engagement Hacker - Algorithm Comment & Community Poll Engine.
Generates high-engagement psychological pinned comments, controversial debate questions,
and viral YouTube Community Polls to trigger the 2026 algorithm comment velocity signal.
"""
import argparse
import json
import sys
from pathlib import Path

PINNED_COMMENT_FRAMEWORKS = [
    {
        "type": "The Ethical Dilemma (Split Opinion)",
        "format": "Honest question: Agar aapko pata chale ki {twist}, to kya aap {choice_a} karenge ya {choice_b}? 👇 Apni sachhi raye comment me batao, dekhte hain kitne log sach bolte hain!"
    },
    {
        "type": "The Personal Reality Check",
        "format": "Sach sach batana: Kya aapne kabhi {experience}? (Haan ya Nahi) 👇 90% log accept nahi karte, lekin sach yahi hai!"
    },
    {
        "type": "The Unpopular Challenge",
        "format": "Controversial Opinion: {challenge_statement}. Kya aap mujhse agree karte ho ya main galat hoon? 👇 Comment me apna logic likho!"
    }
]

COMMUNITY_POLLS = [
    {
        "style": "The Reality Check Poll",
        "question": "Aapke hisaab se sabse bada paisa barbaad karne wala trap kaun sa hai?",
        "options": [
            "Credit Card 'Minimum Due' 💳",
            "Zero Cost EMI 📱",
            "Gym / Course Subscriptions 🏋️",
            "Impulse Online Shopping 🛍️"
        ]
    },
    {
        "style": "The Psychology Trap Poll",
        "question": "Jab aap overthinking karte ho, to sabse zyada dimaag me kya chalta hai?",
        "options": [
            "Past ki purani galtiyan 🔁",
            "Future ka anjaana darr 😰",
            "Log mere baare me kya sochenge 👥",
            "Sab theek chal raha hai fir bhi bechaini 🤯"
        ]
    }
]


def generate_engagement_package(topic: str, dilemma_context: str = "") -> dict:
    clean_topic = topic.strip()
    
    # Generate Pinned Comments
    pinned_comments = []
    for f in PINNED_COMMENT_FRAMEWORKS:
        if "Ethical" in f["type"]:
            text = f["format"].format(
                twist=f"{clean_topic} ka pura sach 100% rigged hai",
                choice_a="apne paise bacha kar chup rahenge",
                choice_b="apne doston ko alert karenge"
            )
        elif "Reality Check" in f["type"]:
            text = f["format"].format(
                experience=f"{clean_topic} ke chakkar me aakar nuksan uthaya hai"
            )
        else:
            text = f["format"].format(
                challenge_statement=f"{clean_topic} par 90% log galat tareeqe se react karte hain"
            )
        pinned_comments.append({
            "framework": f["type"],
            "comment_text": text,
            "target_metric": "30%+ Viewer Comment Velocity"
        })

    return {
        "topic": clean_topic,
        "pinned_comments": pinned_comments,
        "community_polls": COMMUNITY_POLLS,
        "algorithmic_benefit": "High comment frequency signals viewer passion, triggering YouTube browse feature recommendations."
    }


def main():
    parser = argparse.ArgumentParser(description="Community Engagement Hacker")
    parser.add_argument("topic", help="Video topic")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    pkg = generate_engagement_package(args.topic)

    if args.json:
        print(json.dumps(pkg, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print(f"💬 COMMUNITY ENGAGEMENT HACKER: ALGORITHM PACK FOR '{pkg['topic']}'")
    print("=" * 65)

    print("\n📌 TOP 3 HIGH-PSYCHOLOGY PINNED COMMENTS:")
    for i, p in enumerate(pkg["pinned_comments"], 1):
        print(f"\n  [{i}] {p['framework']}")
        print(f"      \"{p['comment_text']}\"")
        print(f"      📈 Target: {p['target_metric']}")

    print("\n" + "=" * 65)
    print("📊 2 VIRAL YOUTUBE COMMUNITY TAB POLLS (Pre/Post Launch):")
    for i, poll in enumerate(pkg["community_polls"], 1):
        print(f"\n  [{i}] {poll['style']}:")
        print(f"      Question: \"{poll['question']}\"")
        for opt in poll["options"]:
            print(f"        • {opt}")

    print("\n" + "=" * 65)
    print("💡 ALGORITHM RULE: Pin comment #1 within 60 seconds of video upload,")
    print("   and heart/reply to the first 10 comments to trigger viral velocity!")
    print("=" * 65)


if __name__ == "__main__":
    main()
