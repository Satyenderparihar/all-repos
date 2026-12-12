#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engine.py — Google Flow Autopilot Thumbnail Engine for Satyanarayan Studio.

Binds creator likeness from character sheets, 85mm prime lens optics,
chiaroscuro lighting, negative space safe zones, hero curiosity props,
and invokes Google Flow Banana Nano 2.1 / Imagen 3 for 4K thumbnail base art.

Usage:
    python engine.py --topic "72 Hours Rule" --prop "antique brass clock" --out-prompt
    python engine.py --run --topic "Overthinking" --tag "30 सेकंड का नियम" --headline "STOP IT"
"""

import os
import sys
import argparse

STUDIO_ROOT = "/data/user/0/com.termux/files/home/projects/satyanarayan_mobile_studio/satyanarayan_mobile_studio"


def generate_flow_prompt(topic, hero_prop="ticking brass clock", aspect="16:9"):
    """Synthesize broadcast-grade Google Flow prompt adhering to all thumbnail laws."""
    aspect_str = "16:9 widescreen YouTube thumbnail composition" if aspect == "16:9" else "9:16 vertical Instagram Reels cover"
    prompt = (
        f"Master {aspect_str}, photorealistic cinematic 8k portrait photograph. "
        f"A young Indian man in his late 20s with short neat black hair, clean groomed stubble, "
        f"and thin gold wire aviator glasses, wearing a sleek modern dark charcoal crewneck sweater. "
        f"Exact likeness matching creator face reference photo. "
        f"He is standing in the right third of the frame, holding a {hero_prop} with sharp contact shadows. "
        f"His facial expression is intense, curious, and investigative, making direct eye contact with the viewer. "
        f"Lighting is dramatic chiaroscuro with a subtle warm golden rim light outlining his shoulders and a soft warm vignette. "
        f"Background is a simple, minimalist, elegant textured dark charcoal matte studio wall with ZERO clutter, zero gadgets, and zero text. "
        f"The entire left half (45% of frame) is dedicated clean negative space reserved for typography. "
        f"Shot on 85mm f/1.4 prime cinema lens, shallow depth of field, natural skin texture, 8k resolution, raw authentic photo."
    )
    return prompt


def main():
    parser = argparse.ArgumentParser(description="Google Flow Autopilot Thumbnail Engine")
    parser.add_argument("--topic", type=str, default="Japanese 72 Hour Secret", help="Thumbnail topic")
    parser.add_argument("--prop", type=str, default="antique golden pocket watch", help="Single hero curiosity prop")
    parser.add_argument("--aspect", type=str, default="16:9", choices=["16:9", "9:16"], help="Aspect ratio")
    parser.add_argument("--out-prompt", action="store_true", help="Print prompt only")
    parser.add_argument("--run", action="store_true", help="Launch auto flow thumbnail pipeline")
    args = parser.parse_args()

    prompt = generate_flow_prompt(args.topic, hero_prop=args.prop, aspect=args.aspect)
    
    if args.out_prompt:
        print("=== SYNTHESIZED GOOGLE FLOW THUMBNAIL PROMPT ===")
        print(prompt)
        return

    print("🍌 Google Flow Autopilot Thumbnail Engine Active")
    print(f"Topic: {args.topic}")
    print(f"Hero Prop: {args.prop}")
    print(f"Aspect: {args.aspect}")
    print(f"\nPrompt:\n{prompt}\n")

    if args.run:
        auto_script = os.path.join(STUDIO_ROOT, "auto_flow_thumbnail.py")
        if os.path.exists(auto_script):
            os.system(f"{sys.executable} {auto_script} --topic '{args.topic}'")


if __name__ == "__main__":
    main()
