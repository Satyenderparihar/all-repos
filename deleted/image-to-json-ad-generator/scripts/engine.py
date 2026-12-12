#!/usr/bin/env python3
"""
Image-to-JSON Prompt & Multi-Angle Ad Generator Core Engine
Orchestrates multimodal visual extraction, multi-angle camera prompt synthesis, and direct-response ad creative suites.
"""

import sys
import os
import json
import argparse

def generate_multi_angle_prompts(subject_name, material_style="Matte Aluminum & Memory Foam Leather", accent_color="Champagne Gold"):
    """
    Generates strict multi-angle and turnaround camera prompts based on product specs.
    """
    return {
        "side_view_90_lateral": {
            "name": "90-degree Lateral Side Profile (Strict Side View)",
            "prompt": (
                f"Strict 90-degree lateral side profile of {subject_name} featuring {material_style} and {accent_color} accents. "
                f"Flat orthographic perspective silhouette showing precise depth, ear-cup/profile thickness, and contour seams. "
                f"Neutral studio grey background, dual subtle rim lighting tracing outer edges, perfectly horizontal eye-level camera, "
                f"orthographic framing, zero perspective distortion, 8k resolution, commercial tech photography."
            ),
            "negative_prompt": "angled view, front view, 3/4 perspective, perspective skew, warped contours, blurred details, cropped edges",
            "aspect_ratio": "1:1",
            "camera_angle": "90° Lateral Profile",
            "lighting": "Dual-Rim Studio Contour Lighting"
        },
        "four_angle_turnaround_sheet": {
            "name": "4-Angle Turnaround Consistency Grid",
            "prompt": (
                f"Industrial design product turnaround sheet of {subject_name} across a unified horizontal canvas: "
                f"Front view, 90-degree left lateral profile, 90-degree right lateral profile, and rear view. "
                f"Strictly consistent scale and geometry across all angles, uniform neutral studio lighting, seamless pure white background, "
                f"clean industrial design portfolio format, hyper-detailed textures."
            ),
            "negative_prompt": "inconsistent proportions, perspective shift, overlapping shadows, messy layout, mismatched details",
            "aspect_ratio": "16:9",
            "camera_angle": "Orthographic 4-View Grid",
            "lighting": "Even Diffused Softbox Studio Setup"
        },
        "dynamic_isometric_hero_45": {
            "name": "45-degree Dynamic Low-Angle Floating Hero",
            "prompt": (
                f"Dynamic 45-degree angle floating shot of {subject_name} hovering gracefully over a minimalist dark stone pedestal. "
                f"One side angled toward lens highlighting premium texture and finish, dramatic {accent_color} rim lighting defining curves, "
                f"subtle soft-contact grounding shadow, cinematic dark studio atmosphere, pin-sharp macro focus."
            ),
            "negative_prompt": "flat lighting, overexposed, low detail, washed out colors, noisy background",
            "aspect_ratio": "4:5",
            "camera_angle": "45° Isometric Hero",
            "lighting": "Cinematic Three-Point Lighting with Warm Rim"
        },
        "top_down_knolling_flatlay": {
            "name": "0-degree Overhead Knolling Flat Lay",
            "prompt": (
                f"Direct 90-degree overhead top-down flat lay shot of {subject_name}, organized in a clean geometric knolling arrangement "
                f"with minimalist aesthetic accessories on a textured concrete surface. Soft daylight diffusion, soft grounding shadows."
            ),
            "negative_prompt": "tilted perspective, harsh direct flash, cluttered arrangement",
            "aspect_ratio": "1:1",
            "camera_angle": "0° Overhead Top-Down",
            "lighting": "Diffused Daylight Softbox"
        }
    }

def generate_ad_campaign(subject_name, target_audience="Tech Enthusiasts & Modern Professionals"):
    """
    Synthesizes high-converting direct-response ad creatives across 3 core platforms.
    """
    return {
        "format_1_feed_feature_callout": {
            "platform": "Instagram & Facebook Feed (4:5)",
            "visual_direction": "Strict 90° side profile with sleek floating callout lines highlighting key millimeter-engineered features.",
            "hook_headline": f"Redefining Comfort with {subject_name}.",
            "primary_copy": (
                f"Engineered down to the millimeter. {subject_name} combines aerospace-grade lightweight materials "
                f"with ergonomic zero-fatigue contours. Feel the difference from day one."
            ),
            "callouts": [
                "Aerospace-Grade Alloy Frame",
                "Custom Engineered Drivers",
                "Ultra-Soft Ergonomic Memory Fit",
                "All-Day 40-Hour Battery"
            ],
            "cta": "Shop Now - Exclusive 20% Launch Discount"
        },
        "format_2_reel_scroll_stopper": {
            "platform": "Instagram Reels & TikTok (9:16 Vertical Video)",
            "visual_direction": "Rapid 3-beat visual hook: Front Hero Shot (0.8s) -> Snap Zoom to 90° Side Profile (1.2s) -> Macro Hinge/Seam Detail (1.5s).",
            "on_screen_hook": f"Why standard {subject_name} designs hurt after 30 minutes.",
            "spoken_script": (
                f"Most designs look sleek from the front, but their side profile tells the real story. "
                f"Watch how {subject_name} eliminates bulk and pressure points completely. Swipe up to hear the sound test."
            ),
            "cta": "Swipe Up / Tap Link in Bio"
        },
        "format_3_spec_comparison_story": {
            "platform": "Instagram Stories & Display Banners (9:16 & 1:1)",
            "visual_direction": "Split screen or side-by-side silhouette: Bulky Generic Competitor vs. Ultra-Slim Ergonomic Silhouette.",
            "hook_headline": "Maximum Performance. Zero Bulk.",
            "primary_copy": (
                f"Don't compromise on style or acoustic power. Upgrade to {subject_name} for featherlight all-day performance."
            ),
            "cta": "Claim Yours Today"
        }
    }

def main():
    parser = argparse.ArgumentParser(description="Image-to-JSON Prompt & Multi-Angle Ad Generator")
    parser.add_argument("subject", nargs="?", default="Luxury Matte Black Wireless Headphones", help="Subject or Product Name")
    parser.add_argument("--materials", default="Matte Aluminum & Leather", help="Product materials specification")
    parser.add_argument("--accent", default="Champagne Gold", help="Accent color or trim detail")
    parser.add_argument("--output", "-o", default=None, help="Output JSON file path")
    parser.add_argument("--format", choices=["json", "markdown"], default="json", help="Output format")
    args = parser.parse_args()

    data = {
        "metadata": {
            "tool": "Image-to-JSON Prompt & Multi-Angle Ad Generator",
            "version": "1.0.0",
            "source_workflow": "Instagram Reel (@vidit.creates / DbwFowCSj_y)"
        },
        "subject": {
            "name": args.subject,
            "materials": args.materials,
            "accent": args.accent
        },
        "angle_prompts": generate_multi_angle_prompts(args.subject, args.materials, args.accent),
        "ad_campaign": generate_ad_campaign(args.subject)
    }

    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            if args.format == "json":
                json.dump(data, f, indent=2, ensure_ascii=False)
            else:
                f.write(f"# Campaign: {args.subject}\n\n")
                f.write("## Multi-Angle Prompts\n\n")
                for k, v in data["angle_prompts"].items():
                    f.write(f"### {v['name']}\n**Prompt:** `{v['prompt']}`\n\n")
        print(f"✅ Generated output saved to: {args.output}")
    else:
        print(json.dumps(data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
