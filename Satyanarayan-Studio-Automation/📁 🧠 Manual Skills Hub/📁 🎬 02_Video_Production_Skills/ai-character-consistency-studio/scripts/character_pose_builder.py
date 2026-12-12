#!/usr/bin/env python3
"""AI Character Consistency Studio - Multi-Pose & Face-Lock Prompt Engine.
Generates zero-distortion prompt payloads for Google Flow (Nano Banana / Imagen 3)
anchored to the host's real photos in 00_Host_and_Character_Sheets.
"""
import argparse
import json
import os
import sys
from pathlib import Path

CHARACTER_SHEET_DIR = Path("/storage/emulated/0/Satyanarayan_Studio/00_Host_and_Character_Sheets")

POSES = {
    "investigator": {
        "name": "The Forensic Investigator",
        "action": "holding a classified dossier paper folder, looking intently at camera with focused analytical gaze",
        "lighting": "moody dark studio, subtle warm edge light, deep shadows, 50mm documentary prime lens",
        "negative_space": "empty upper-right quadrant for evidence stickers and case notes",
        "expression": "serious, sharp, investigative"
    },
    "pointing": {
        "name": "The Dynamic Pointer",
        "action": "raising right hand pointing directly towards the upper right corner of the frame",
        "lighting": "cinematic split lighting, subtle cool rim glow on left shoulder, clean dark charcoal background",
        "negative_space": "huge clear space on upper right for kinetic headlines and charts",
        "expression": "confident, engaged, instructional"
    },
    "shocked": {
        "name": "The Disbelief / Shock Reaction",
        "action": "one hand touching chin in deep disbelief, eyes slightly widened looking directly at camera",
        "lighting": "dramatic high-contrast chiaroscuro lighting, subtle flame amber glow on right cheek",
        "negative_space": "clear right half for shocking headline or burning object",
        "expression": "astonished, alarmed, intense realization"
    },
    "financial_analyst": {
        "name": "The Money / Scam Exposé",
        "action": "holding a currency note or credit card between fingers, analyzing it with skepticism",
        "lighting": "dark luxury banking vault ambiance, subtle cyan and gold rim lighting",
        "negative_space": "empty top-right space for financial loss percentages",
        "expression": "skeptical, knowing, authoritative"
    },
    "thinking": {
        "name": "The Deep Thinker / Paradox",
        "action": "hand gently resting on chin, looking slightly upward in contemplative thought",
        "lighting": "soft diffused directional studio light, subtle dark vignette",
        "negative_space": "large open negative space above head for animated thought bubbles or diagrams",
        "expression": "curious, introspective, wondering"
    },
    "warning": {
        "name": "The Stop / Red Alert Warning",
        "action": "raising open palm forward in a stop gesture towards viewer, looking urgent",
        "lighting": "subtle crimson emergency warning backlight, crisp key light on glasses and face",
        "negative_space": "open upper area for critical caution badge",
        "expression": "urgent, direct, commanding attention"
    },
    "tech_explainer": {
        "name": "The Silicon Valley / Modern Tech Host",
        "action": "holding a sleek dark tablet or pointing to an invisible holographic screen",
        "lighting": "clean modern tech studio, electric cyan rim light along shoulders, minimalist charcoal backdrop",
        "negative_space": "clean right side for software UI or data viz mockup",
        "expression": "calm, articulate, high-intellect"
    }
}


def build_character_prompt(pose_key: str, topic_context: str = "", aspect: str = "16:9") -> dict:
    if pose_key not in POSES:
        raise ValueError(f"Unknown pose: {pose_key}. Available: {list(POSES.keys())}")

    p = POSES[pose_key]
    
    # Check for local character reference photo
    ref_files = []
    if CHARACTER_SHEET_DIR.exists():
        for f in CHARACTER_SHEET_DIR.glob("*.*"):
            if f.suffix.lower() in [".jpg", ".jpeg", ".png"]:
                ref_files.append(str(f))

    # Formulate Google Flow Nano Banana 2.1 zero-distortion prompt
    context_line = f" discussing {topic_context}" if topic_context else ""
    prompt_text = (
        f"A cinematic documentary photo of the Indian male creator wearing modern wire-frame glasses, "
        f"dark jacket over crewneck,{context_line} {p['action']}. "
        f"Authentic facial features 100% preserved, realistic skin texture, sharp focus on eyes and glasses. "
        f"{p['lighting']}. {p['negative_space']}. Composition: {aspect} widescreen, uncluttered, professional."
    )

    return {
        "pose_id": pose_key,
        "pose_name": p["name"],
        "expression": p["expression"],
        "aspect_ratio": aspect,
        "flow_prompt": prompt_text,
        "character_reference_available": len(ref_files) > 0,
        "reference_files": ref_files[:3],
        "safe_zone": p["negative_space"]
    }


def main():
    parser = argparse.ArgumentParser(description="AI Character Consistency Studio")
    parser.add_argument("--pose", choices=list(POSES.keys()), default="investigator", help="Signature creator pose")
    parser.add_argument("--topic", default="", help="Video topic context")
    parser.add_argument("--aspect", choices=["16:9", "9:16"], default="16:9", help="Target aspect ratio")
    parser.add_argument("--all", action="store_true", help="Generate all signature poses")
    parser.add_argument("--json", action="store_true", help="Output JSON payload")
    args = parser.parse_args()

    if args.all:
        results = [build_character_prompt(k, args.topic, args.aspect) for k in POSES.keys()]
    else:
        results = [build_character_prompt(args.pose, args.topic, args.aspect)]

    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print("🎭 AI CHARACTER CONSISTENCY STUDIO: SIGNATURE POSE ENGINE")
    print("=" * 65)
    for r in results:
        print(f"\n📸 Pose: {r['pose_name']} [{r['pose_id']}]")
        print(f"   Expression: {r['expression']} | Aspect: {r['aspect_ratio']}")
        print(f"   Negative Space: {r['safe_zone']}")
        print(f"   🍌 Flow Prompt:")
        print(f"   \"{r['flow_prompt']}\"")
        if r["reference_files"]:
            print(f"   📎 Anchored to Face Reference: {Path(r['reference_files'][0]).name}")
    print("\n" + "=" * 65)


if __name__ == "__main__":
    main()
