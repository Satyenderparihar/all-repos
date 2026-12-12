#!/usr/bin/env python3
"""Binge-Outro Architect - Zero-Drop End-Screen & Session Watch-Time Engine.
Eliminates viewer drop-off in final 15 seconds by crafting seamless cliffhanger bridges
into the next video and formatting YouTube End-Screen element coordinate layouts.
"""
import argparse
import json
import sys
from pathlib import Path

OUTRO_FRAMEWORKS = [
    {
        "type": "The Direct Sequel Cliffhanger",
        "script": "Lekin agar aapko lagta hai ki {current_topic} ka trap यहीं khatam ho gaya, to screen par dikh rahi is agle case study me jo hua, wo aur bhi zyada hairatangez hai... abhi click karo aur pura sach dekho.",
        "psychology": "Unresolved cognitive tension forcing immediate click to relieve curiosity"
    },
    {
        "type": "The Missing Puzzle Piece",
        "script": "Is pure khel ko samajhne ke liye ek secret jaan-na aur zaroori hai, jo maine is video me breakdown kiya hai. Abhi tap karo!",
        "psychology": "Framing the next video as a required companion, not optional"
    }
]


def generate_binge_outro(current_topic: str, next_video_title: str = "The ₹10,000 Crore Banking Scam") -> dict:
    bridges = []
    for f in OUTRO_FRAMEWORKS:
        text = f["script"].format(current_topic=current_topic)
        bridges.append({
            "framework": f["type"],
            "spoken_script": text,
            "psychology": f["psychology"]
        })

    # Exact YouTube Studio End-Screen Coordinates (1920x1080)
    end_screen_layout = {
        "duration_sec": 15.0,
        "video_element": {"x": 1180, "y": 320, "w": 640, "h": 360, "type": "Best for Viewer / Specific Video"},
        "subscribe_element": {"x": 350, "y": 480, "w": 180, "h": 180, "type": "Channel Avatar Hover"},
        "safe_zone": "Keep left-middle clear for spoken host cliffhanger"
    }

    return {
        "current_video": current_topic,
        "next_video_hook": next_video_title,
        "outro_bridges": bridges,
        "youtube_end_screen_coordinates": end_screen_layout
    }


def main():
    parser = argparse.ArgumentParser(description="Binge-Outro Architect")
    parser.add_argument("topic", help="Current video topic")
    parser.add_argument("--next", default="Next Deep Dive Case Study", help="Title of next recommended video")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    pkg = generate_binge_outro(args.topic, args.next)

    if args.json:
        print(json.dumps(pkg, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print(f"🔄 BINGE-OUTRO ARCHITECT: ZERO-DROP END-SCREEN FOR '{pkg['current_video']}'")
    print("=" * 65)
    print("\n👑 THE INVIOLABLE OUTRO LAW:")
    print("   NEVER say 'So guys like and subscribe'. NEVER wave goodbye.")
    print("   Jump directly into the next curiosity cliffhanger on the final frame!")
    print("\n🎬 RECOMMENDED CLIFFHANGER BRIDGES:")
    for i, b in enumerate(pkg["outro_bridges"], 1):
        print(f"\n  [{i}] {b['framework']}:")
        print(f"      \"{b['spoken_script']}\"")
        print(f"      💡 Psychology: {b['psychology']}")
    print("\n" + "=" * 65)


if __name__ == "__main__":
    main()
