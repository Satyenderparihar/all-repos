#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Satyanarayan Mobile Studio — Universal Graphic Design & AI Prompt Generator
Based on 'Graphic Designing: Complete Domain Knowledge + AI' (Satyanarayan AI Research Centre)

Generates:
1. 8-Part AI Image Generation Prompt for Google Flow (Nano Banana 2.1 / Imagen 3)
2. Exact Font Pairings (from 232 Fonts Catalog + Hindi Devanagari Standards)
3. 60-30-10 Industry Color Palettes (72 Named Colors)
4. Typographic Post-Processing Specifications (Line-height, Matra Padding, Stroke)
"""

import sys
import argparse
import json

PALETTES = {
    "education": {
        "name": "Education / Coaching",
        "dominant": "#1E3A8A", # Navy
        "secondary": "#FFFFFF", # White
        "accent": "#F59E0B", # Amber
        "body_text": "#0F172A",
        "surface": "#DBEAFE",
        "fonts_en": ("Anton", "Inter"),
        "fonts_hi": ("Teko Bold", "Mukta Regular")
    },
    "food": {
        "name": "Food / Restaurant",
        "dominant": "#DC2626", # Tomato Red
        "secondary": "#FFF7ED", # Warm Cream
        "accent": "#F59E0B", # Mustard
        "body_text": "#1F2937",
        "surface": "#7A1F1F",
        "fonts_en": ("Lobster", "Open Sans"),
        "fonts_hi": ("Baloo 2 ExtraBold", "Hind Regular")
    },
    "healthcare": {
        "name": "Healthcare / Clinic",
        "dominant": "#0D9488", # Medical Teal
        "secondary": "#FFFFFF", # White
        "accent": "#F97316", # Orange
        "body_text": "#134E4A",
        "surface": "#CCFBF1",
        "fonts_en": ("Montserrat Bold", "Lato Regular"),
        "fonts_hi": ("Mukta Bold", "Hind Regular")
    },
    "luxury": {
        "name": "Luxury / Jewellery",
        "dominant": "#0A0A0A", # Jet Black
        "secondary": "#1F1F1F", # Dark Charcoal
        "accent": "#D4AF37", # 24K Gold
        "body_text": "#FAFAF5",
        "surface": "#7A1F1F",
        "fonts_en": ("Cinzel Bold", "Playfair Display"),
        "fonts_hi": ("Rozha One", "Tiro Devanagari Hindi")
    },
    "festive": {
        "name": "Festive (Diwali/Wedding)",
        "dominant": "#7A1F1F", # Deep Maroon
        "secondary": "#D4AF37", # 24K Gold
        "accent": "#FF7A00", # Auspicious Saffron
        "body_text": "#FFF7E0",
        "surface": "#14532D",
        "fonts_en": ("Cinzel Decorative", "EB Garamond"),
        "fonts_hi": ("Yatra One", "Tiro Devanagari Hindi")
    },
    "tech": {
        "name": "Tech / SaaS / AI",
        "dominant": "#0F172A", # Midnight Slate
        "secondary": "#FFFFFF", # Clean White
        "accent": "#06B6D4", # Electric Cyan
        "body_text": "#6366F1",
        "surface": "#94A3B8",
        "fonts_en": ("Orbitron", "Exo 2"),
        "fonts_hi": ("Rajdhani Bold", "Poppins Devanagari")
    },
    "fitness": {
        "name": "Fitness / Gym / Sports",
        "dominant": "#0A0A0A", # Jet Black
        "secondary": "#1F1F1F", # Dark Carbon
        "accent": "#84CC16", # Neon Lime
        "body_text": "#FFFFFF",
        "surface": "#71717A",
        "fonts_en": ("Bebas Neue", "Open Sans"),
        "fonts_hi": ("Khand Bold", "Hind Bold")
    },
    "real_estate": {
        "name": "Real Estate / Premium Living",
        "dominant": "#1E3A8A", # Navy
        "secondary": "#F5F5DC", # Sand Beige
        "accent": "#D4AF37", # Gold
        "body_text": "#0F172A",
        "surface": "#E2CBA0",
        "fonts_en": ("Playfair Display", "Montserrat"),
        "fonts_hi": ("Poppins Devanagari", "Mukta Regular")
    },
    "finance": {
        "name": "Finance / Fintech",
        "dominant": "#0F172A", # Midnight Navy
        "secondary": "#FFFFFF", # White
        "accent": "#10B981", # Emerald Growth Green
        "body_text": "#2563EB",
        "surface": "#E5E7EB",
        "fonts_en": ("DM Sans", "Inter"),
        "fonts_hi": ("Poppins Devanagari", "Hind Regular")
    }
}

STYLES = {
    "minimalist": "MINIMALIST design style, vast white negative space, single hero subject, subtle directional light",
    "luxury": "LUXURY PREMIUM design style, black and gold palette, generous breathing space, marble texture, chiaroscuro spotlight",
    "cyberpunk": "NEON CYBERPUNK design style, dark midnight room, vibrant electric cyan and magenta edge rim lighting, subtle scanlines",
    "corporate": "CORPORATE PROFESSIONAL design style, clean grid layout, authentic people, trustworthy, softbox lighting",
    "festive": "INDIAN ETHNIC FESTIVE design style, ornate gold mandala patterns, deep maroon silk texture, glowing brass oil lamps",
    "retro": "RETRO VINTAGE design style, warm faded palette, 35mm film grain, authentic nostalgia, slab serif aesthetic",
    "flat": "FLAT VECTOR design style, clean geometric shapes, bold solid fills, no shadows, edtech explainer style",
    "grunge": "GRUNGE STREET CULTURE design style, distressed weathered texture, spray paint stencils, raw high-contrast"
}

DELIVERABLES = {
    "youtube_thumbnail": ("YouTube thumbnail, 16:9 widescreen", "16:9", "subject on right third, left two-thirds clean negative space for headline"),
    "insta_post": ("Instagram post, 4:5 vertical portrait", "4:5", "clean centered layout with generous margins for copy and branding"),
    "insta_reel": ("Instagram reel cover / story, 9:16 vertical", "9:16", "middle vertical safe-zone (top 250px and bottom 300px clear of copy)"),
    "poster": ("Event poster, A3 portrait", "A3 portrait", "strong 3-tier vertical hierarchy, headline at top, event block below"),
    "ad": ("High-converting Meta ad creative, 1:1 square", "1:1", "high conversion layout, product on left, offer headline on right")
}

def generate_design_brief(deliverable="youtube_thumbnail", style="minimalist", industry="education", subject="an Indian teacher with books", headline="EXAM TIPS", language="hindi"):
    deliv_info = DELIVERABLES.get(deliverable, DELIVERABLES["youtube_thumbnail"])
    style_desc = STYLES.get(style, STYLES["minimalist"])
    pal = PALETTES.get(industry, PALETTES["education"])
    
    deliv_name, ratio, layout_space = deliv_info
    
    # 8-part prompt assembly
    part1 = f"{deliv_name}"
    part2 = f"designed in the {style_desc}"
    part3 = f"featuring {subject}"
    part4 = f"composition: {layout_space}"
    part5 = f"strict color palette: dominant {pal['dominant']}, surface {pal['secondary']}, accent {pal['accent']}"
    
    if language == "hindi":
        part6 = f"clean negative space reserved for typography (no text in image generation)"
        fonts = pal["fonts_hi"]
        lh = "1.7x to 1.9x for body; 1.1x for headline"
        tracking = "0 (Strictly zero tracking to preserve Shirorekha)"
    else:
        part6 = f"bold typography '{headline}' in {pal['accent']} with high contrast outline"
        fonts = pal["fonts_en"]
        lh = "1.4x to 1.5x"
        tracking = "-2% for bold headlines, +5% for small uppercase tags"
        
    part7 = f"professional lighting, realistic cultural atmosphere, high clarity"
    part8 = f"photorealistic, 85mm portrait lens, 8k resolution, print-quality, no watermark, no extra text, no blurry edges"
    
    full_prompt = f"{part1}, {part2}, {part3}, {part4}, {part5}, {part6}, {part7}, {part8}."
    
    result = {
        "deliverable": deliverable,
        "aspect_ratio": ratio,
        "industry": pal["name"],
        "ai_image_prompt": full_prompt,
        "recommended_fonts": {
            "headline_font": fonts[0],
            "body_font": fonts[1],
            "language_standard": language.capitalize()
        },
        "color_palette_hexes": {
            "dominant_60": pal["dominant"],
            "secondary_30": pal["secondary"],
            "accent_10": pal["accent"],
            "body_text": pal["body_text"],
            "surface_aux": pal["surface"]
        },
        "typographic_specs": {
            "line_height": lh,
            "tracking": tracking,
            "underline_allowed": False if language == "hindi" else True,
            "matra_padding_required": True if language == "hindi" else False,
            "min_mobile_text_size_px": 140 if deliverable == "youtube_thumbnail" else 72
        }
    }
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Universal Graphic Design & AI Prompt Generator")
    parser.add_argument("--deliverable", choices=list(DELIVERABLES.keys()), default="youtube_thumbnail", help="Deliverable format")
    parser.add_argument("--style", choices=list(STYLES.keys()), default="minimalist", help="Visual design aesthetic")
    parser.add_argument("--industry", choices=list(PALETTES.keys()), default="education", help="Client industry / niche")
    parser.add_argument("--subject", default="an Indian student holding a certificate", help="Subject description")
    parser.add_argument("--headline", default="TOP RANK 2026", help="Target headline text")
    parser.add_argument("--language", choices=["hindi", "english"], default="hindi", help="Target typography language")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    
    args = parser.parse_args()
    brief = generate_design_brief(args.deliverable, args.style, args.industry, args.subject, args.headline, args.language)
    
    if args.json:
        print(json.dumps(brief, indent=2, ensure_ascii=False))
    else:
        print("="*70)
        print("🎨 SATYANARAYAN STUDIO — UNIVERSAL DESIGN SPECIFICATION BRIEF")
        print("="*70)
        print(f"📦 DELIVERABLE: {brief['deliverable'].upper()} ({brief['aspect_ratio']})")
        print(f"🏢 INDUSTRY:    {brief['industry']}")
        print(f"🔤 HEADLINE:    {brief['recommended_fonts']['headline_font']} ({brief['recommended_fonts']['language_standard']})")
        print(f"📄 BODY FONT:   {brief['recommended_fonts']['body_font']}")
        print(f"🎨 PALETTE:     60% {brief['color_palette_hexes']['dominant_60']} | 30% {brief['color_palette_hexes']['secondary_30']} | 10% {brief['color_palette_hexes']['accent_10']}")
        print("-"*70)
        print("🤖 GOOGLE FLOW AI IMAGE GENERATION PROMPT (8-PART FORMULA):")
        print(brief['ai_image_prompt'])
        print("-"*70)
        print("📐 TYPOGRAPHIC POST-PROCESSING RULES:")
        for k, v in brief['typographic_specs'].items():
            print(f"  • {k}: {v}")
        print("="*70)
