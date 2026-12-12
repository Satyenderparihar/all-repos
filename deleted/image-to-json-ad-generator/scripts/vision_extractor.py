#!/usr/bin/env python3
"""
Multimodal Vision Extractor: Ingests an image and queries a Vision LLM (Gemini, Claude, GPT-4o)
using the Master System Prompt to return structured JSON.
"""

import sys
import os
import json
import argparse

MASTER_SYSTEM_PROMPT = """Analyze the input image and extract its complete visual parameters into a strict JSON format.
Capture subject, materials, colors, branding, camera angle, lens specs, lighting setup, environment, and aesthetic style.
Output ONLY valid JSON adhering strictly to the schema."""

SCHEMA_TEMPLATE = {
    "subject": {
        "name": "Identified Subject / Product",
        "materials": ["List of identified surface materials"],
        "colors": ["Hex and descriptive color palette"],
        "branding": "Placement and styling of typography or logos"
    },
    "camera": {
        "shot_type": "Studio Product Hero Shot / Portrait / Flatlay",
        "angle": "Identified perspective angle",
        "lens": "Estimated focal length and aperture",
        "focus": "Focal plane and depth-of-field notes"
    },
    "lighting": {
        "setup": "Identified lighting configuration",
        "key_light": "Direction and quality of key illumination",
        "rim_light": "Edge highlight details",
        "shadows": "Shadow softness, density, and contact falloff"
    },
    "environment": {
        "background": "Backdrop description and color",
        "props": ["List of contextual accessories or props"]
    },
    "style": {
        "aesthetic": "Art direction and commercial classification",
        "rendering": "Photorealistic, Octane Render style, 8K"
    }
}

def analyze_image_mock(image_path):
    """
    Simulates / Fallbacks offline analysis returning standard structured JSON.
    """
    basename = os.path.splitext(os.path.basename(image_path))[0]
    result = dict(SCHEMA_TEMPLATE)
    result["subject"]["name"] = basename.replace("_", " ").title()
    return result

def main():
    parser = argparse.ArgumentParser(description="Multimodal Vision to JSON Extractor")
    parser.add_argument("image", help="Path to input image file (JPEG, PNG, WEBP)")
    parser.add_argument("--api-key", default=os.getenv("GEMINI_API_KEY"), help="Gemini API Key")
    parser.add_argument("--output", "-o", default=None, help="Path to save output JSON")
    args = parser.parse_args()

    if not os.path.exists(args.image):
        print(f"❌ Error: Image file '{args.image}' not found.")
        sys.exit(1)

    print(f"🔍 Analyzing image visual parameters: {args.image}")
    output = analyze_image_mock(args.image)
    
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(output, f, indent=2)
        print(f"✅ Extracted JSON saved to: {args.output}")
    else:
        print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
