# -*- coding: utf-8 -*-
"""Kurzgesagt & Cosmic Science Explainer Style — flat-vibrant vector cosmos, glowing orbits, and infographic scale.

Inspired by Kurzgesagt - In a Nutshell and Aperture:
- Deep cosmic navy and midnight space backdrops
- Flat vibrant vector illustrations with subtle inner gradient glow
- Scale comparison diagrams (microscopic atom to galactic supercluster)
- Clean die-cut vector cutouts on pure magenta for Google Flow
- Crisp, modern typography with electric cyan and amber highlights
"""

NAME = "kurzgesagt"
ALIASES = ["science", "cosmic", "space", "flat_vibrant", "kurzgesagt_science", "astronomy"]

_NEG = ("no photorealism, no 3D render, no messy textures, no grainy film, no dark gritty grime, "
        "no text, no captions, no watermark, no logo, no realistic photograph")

STYLE = {
    "look": {
        "bg": (15, 14, 34), "ink": (250, 250, 255), "muted": (150, 155, 185),
        "accent": (0, 230, 215),           # electric neon cyan
        "accent2": (255, 185, 25),         # vibrant stellar amber
        "accent3": (255, 65, 145),         # cosmic nebula magenta
        "panel": (24, 22, 50, 240),
        "stamp_color": (0, 230, 215), "string_color": (255, 185, 25),
        "caption": "box", "asset_frame": "clean", "photo_frame": "card",
        "letterbox": 0.0, "grade": "eq=contrast=1.10:saturation=1.20",
        "grain": 0, "vignette": True, "transition": "slide", "camera": "drift",
        "kicker_prefix": "SCALE FACTOR", "title_font": "headline",
        "boxes": ["pill", "neon", "label", "outline"],
    },
    "prompt": {
        "clarity": (
            "vibrant flat vector illustration, iconic Kurzgesagt art style, bold geometric shapes, "
            "striking cosmic color contrast, clean dark navy space negative space for on-screen typography"
        ),
        "medium": "flat 2D vector art, clean digital graphic design, Kurzgesagt science infographic aesthetic",
        "lighting": "vibrant self-illuminating neon celestial bodies, glowing orbital rings, clean vector gradients",
        "palette": "deep cosmic space navy #0F0E22, glowing cyan #00E6D7, vibrant solar gold #FFB919, cosmic magenta",
        "camera": {"shot": "macro to universal scale establishing view", "lens": "clean flat perspective", "angle": "straight-on",
                   "movement": "smooth exponential push-in"},
        "mood": "awe-inspiring, curious, philosophical, scientific wonder",
        "quality": "ultra clean vector edges, crisp geometry, vibrant flat saturation",
        "negative": _NEG,
        "asset_medium": "isolated flat vector scientific illustration asset on solid pure magenta background, razor sharp outlines",
    },
}

LAYOUTS_16_9 = {
    "scale_hero": {
        "tag": (0.06, 0.07, 0.44, 0.05), "title": (0.06, 0.14, 0.44, 0.28),
        "center": (0.52, 0.10, 0.44, 0.65),
    },
    "comparison_duo": {
        "tag": (0.06, 0.07, 0.88, 0.05), "title": (0.06, 0.13, 0.88, 0.14),
        "a": (0.10, 0.30, 0.35, 0.45), "b": (0.55, 0.30, 0.35, 0.45),
    },
    "orbit_focus": {
        "title": (0.08, 0.10, 0.84, 0.16),
        "center": (0.28, 0.27, 0.44, 0.38),
        "label": (0.15, 0.67, 0.70, 0.09),
    },
}

LAYOUTS_9_16 = {
    "scale_hero": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "center": (0.10, 0.27, 0.80, 0.42),
    },
    "comparison_duo": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "a": (0.12, 0.26, 0.76, 0.20), "b": (0.12, 0.48, 0.76, 0.20),
    },
}

DEFAULT_MENU = {
    "scene": ["deep cosmic nebula backdrop with glowing distant stars", "solar system planetary orbit vector map",
              "microscopic cellular biology vector landscape", "futuristic dyson sphere megastructure",
              "earth from low orbit flat vibrant vector art", "quantum particle field with glowing energy tracks"],
    "asset": ["glowing vector planet sphere", "dna double-helix infographic model", "scientific space telescope / satellite",
              "cute stylized scientific observer avatar", "atomic nucleus with orbiting electron rings", "black hole event horizon badge"],
}

PLAN = {
    "beat_s": 1.6,
    "mix": {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05},
    "menu": DEFAULT_MENU,
    "accents": ["electric cyan", "solar amber", "cosmic magenta"],
}

BEAT_S = 1.4
MIX = {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05}
