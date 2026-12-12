#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""universal_prompt_engine.py — Universal AI Prompt Generator Engine for Satyanarayan Studio.

Synthesizes broadcast-grade Google Flow (Banana Nano 2.1 & Imagen 3) prompts
for Thumbnails, Video B-roll, Props, and Character Sequences with zero conversational lag (<0.5s).

Usage:
    python universal_prompt_engine.py --type thumbnail --topic "72 Hours Rule" --prop "antique watch"
    python universal_prompt_engine.py --type broll --topic "Japanese Temple" --style vox
    python universal_prompt_engine.py --type character --pose investigator
"""

import os
import sys
import argparse
import json

CHARACTER_TRAITS = (
    "A young Indian man in his late 20s with short neat black hair, clean groomed stubble, "
    "and thin gold wire aviator glasses, wearing a sleek modern dark charcoal crewneck sweater. "
    "Exact likeness matching creator face reference photo. Zero AI plastic distortion, authentic skin texture."
)

STUDIO_LIGHTING = (
    "Dramatic chiaroscuro studio lighting, subtle warm golden rim light tracing his shoulders, "
    "soft warm vignette glow. Simple textured dark charcoal matte studio wall with ZERO clutter, zero gadgets."
)


def generate_thumbnail_prompt(topic, hero_prop="antique golden pocket watch", pose="investigator", aspect="16:9"):
    aspect_desc = "16:9 widescreen YouTube Master Thumbnail" if aspect == "16:9" else "9:16 vertical Instagram Reels Cover"
    pose_desc = {
        "investigator": "standing in the right third of the frame, leaning slightly forward with an intense piercing analytical gaze, making direct eye contact with the viewer.",
        "pointing": "standing in the right third, extending one hand pointing directly toward the negative space on the left, alert urgent expression.",
        "shocked": "standing in the right third, eyes wide with shocking revelation, one hand raised near his cheek in genuine disbelief.",
        "warning": "standing in the right third, holding one open palm firmly toward the camera in a decisive STOP gesture, grave urgent expression.",
        "thinking": "resting chin on fist, looking thoughtfully upward across toward the upper-left, deep philosophical contemplation."
    }.get(pose, "standing in the right third of the frame with an intense curious gaze.")

    prompt = (
        f"Master {aspect_desc}, 8k raw cinematic portrait photography. "
        f"{CHARACTER_TRAITS} "
        f"He is {pose_desc} "
        f"In his hands he holds a {hero_prop} with sharp, authentic contact shadows and tangible metallic textures. "
        f"{STUDIO_LIGHTING} "
        f"The entire left half (45-50% of the frame) is dedicated clean dark charcoal negative space reserved for bold high-contrast typography overlays. "
        f"Shot on 85mm f/1.4 cinema prime lens, shallow depth of field, natural filmic bokeh, 8k resolution, Hasselblad quality, zero text."
    )
    return prompt


def generate_broll_prompt(topic, style="vox"):
    styles_map = {
        "vox": "Tactile collage style on textured waxy cream archival paper, subtle paper creases, matte gouache illustration, archival forensic aesthetic.",
        "stickman": "Clean minimalist white ink stickman on solid magenta background (#FF00FF) for chroma-keying, bold comic ink outlines, drop shadow.",
        "noir": "Moody chiaroscuro crime documentary aesthetic, deep shadows, single harsh spotlight pool, red string conspiracy board, vintage 35mm grain.",
        "doodle": "Warm sketchbook paper texture, hand-drawn crayon sketch lines, soft pastel yellow and cyan accent circles, loose energetic linework."
    }
    style_desc = styles_map.get(style, styles_map["vox"])
    prompt = (
        f"Cinematic documentary visual asset for {topic}. {style_desc} "
        f"High contrast, editorial broadcast quality, 8k resolution, centered composition, ultra-clean edges."
    )
    return prompt


def main():
    parser = argparse.ArgumentParser(description="Universal Prompt Generator Engine")
    parser.add_argument("--type", type=str, default="thumbnail", choices=["thumbnail", "broll", "character"], help="Prompt type")
    parser.add_argument("--topic", type=str, default="Overthinking 30s Rule", help="Topic")
    parser.add_argument("--prop", type=str, default="antique ticking gold clock", help="Hero curiosity prop")
    parser.add_argument("--pose", type=str, default="investigator", choices=["investigator", "pointing", "shocked", "warning", "thinking"], help="Host pose")
    parser.add_argument("--style", type=str, default="vox", choices=["vox", "stickman", "noir", "doodle"], help="B-roll style")
    parser.add_argument("--aspect", type=str, default="16:9", choices=["16:9", "9:16"], help="Aspect ratio")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    if args.type == "thumbnail":
        p = generate_thumbnail_prompt(args.topic, hero_prop=args.prop, pose=args.pose, aspect=args.aspect)
    elif args.type == "broll":
        p = generate_broll_prompt(args.topic, style=args.style)
    else:
        p = f"{CHARACTER_TRAITS} {STUDIO_LIGHTING} Pose: {args.pose}."

    if args.json:
        print(json.dumps({"type": args.type, "topic": args.topic, "prompt": p}, indent=2))
    else:
        print(f"🎬 [Universal Prompt Engine: {args.type.upper()}]")
        print(f"Topic: {args.topic}")
        print("-" * 60)
        print(p)
        print("-" * 60)


if __name__ == "__main__":
    main()
