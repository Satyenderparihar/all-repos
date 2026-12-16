# -*- coding: utf-8 -*-
"""Johnny Harris & Vox Geopolitical Style — satellite terrain maps, strategic corridors, and tactical HUD overlays.

Inspired by Johnny Harris, Vox Borders, and RealLifeLore:
- Dark slate topographic terrain and high-altitude satellite views
- Glowing geopolitical border lines and maritime trade choke-points
- Tactical flight paths, radar rings, and coordinate crosshairs
- Clean vector map cutouts on pure magenta for Google Flow
- High-contrast tactical typography with glowing warning orange and radar cyan
"""

NAME = "geopolitical"
ALIASES = ["map", "borders", "satellite", "harris", "geopolitical_map", "chokepoint", "geopolitics"]

_NEG = ("no cartoon, no flat doodle, no childish sketch, no low-res blurry map, "
        "no messy text, no watermark, no logo, no distorted geography, no random clutter")

STYLE = {
    "look": {
        "bg": (14, 18, 25), "ink": (245, 248, 252), "muted": (140, 150, 168),
        "accent": (255, 120, 30),          # tactical warning orange
        "accent2": (0, 220, 255),          # strategic corridor cyan
        "accent3": (235, 45, 55),          # border conflict crimson
        "panel": (20, 26, 38, 240),
        "stamp_color": (255, 120, 30), "string_color": (0, 220, 255),
        "caption": "box", "asset_frame": "clean", "photo_frame": "card",
        "letterbox": 0.04, "grade": "eq=contrast=1.15:saturation=1.08:gamma=0.96",
        "grain": 1, "vignette": True, "transition": "wipe", "camera": "zoom_in",
        "kicker_prefix": "COORDINATES", "title_font": "headline",
        "boxes": ["pill", "neon", "label", "outline"],
    },
    "prompt": {
        "clarity": (
            "detailed high-altitude satellite topographic map perspective, strategic geopolitical terrain, "
            "dark oceanic contrast, crisp coastline contours, ample negative space for tactical HUD text and data"
        ),
        "medium": "high-resolution satellite terrain photography blended with sleek digital cartography and elevation relief",
        "lighting": "subtle atmospheric low-orbit sun glare across mountain relief, high-contrast dark ocean surface",
        "palette": "deep slate blue ocean #0E141B, tactical amber-orange #FF781E, radar cyan #00DCFF, muted landmass tones",
        "camera": {"shot": "high-altitude orbital oblique satellite view", "lens": "telephoto cartographic perspective",
                   "angle": "35-degree top-down oblique angle", "movement": "steady downward satellite tracking zoom"},
        "mood": "high-stakes international intrigue, strategic tension, investigative forensic depth",
        "quality": "crisp geographical coastlines, sharp mountain ridge topography, broadcast documentary quality",
        "negative": _NEG,
        "asset_medium": "isolated tactical geopolitical asset or military vehicle cutout on solid pure magenta background, razor sharp outlines",
    },
}

LAYOUTS_16_9 = {
    "chokepoint_split": {
        "tag": (0.06, 0.07, 0.44, 0.05), "title": (0.06, 0.14, 0.44, 0.28),
        "center": (0.52, 0.10, 0.44, 0.65),
    },
    "satellite_recon": {
        "title": (0.06, 0.08, 0.88, 0.14),
        "a": (0.08, 0.25, 0.40, 0.50), "b": (0.52, 0.25, 0.40, 0.50),
    },
    "tactical_briefing": {
        "tag": (0.06, 0.07, 0.35, 0.05),
        "center": (0.30, 0.14, 0.40, 0.50),
        "label": (0.10, 0.66, 0.80, 0.10),
    },
}

LAYOUTS_9_16 = {
    "chokepoint_split": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "center": (0.10, 0.26, 0.80, 0.44),
    },
    "satellite_recon": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "a": (0.12, 0.26, 0.76, 0.20), "b": (0.12, 0.48, 0.76, 0.20),
    },
}

RECIPES = {
    "chokepoint_corridor": {
        "layout": "chokepoint_split", "bg": "satellite",
        "items": [
            {"type": "kicker", "text": "STRATEGIC CHOKEPOINT // 26°N 56°E"},
            {"type": "title", "text": "दुनिया का सबसे *संवेदनशील* समुद्री रास्ता", "box": "strip", "at": "WORD"},
            {"type": "asset", "name": "ASSET_CONTAINER_SHIP", "slot": "center", "at": "WORD"},
        ],
    },
    "border_dispute": {
        "layout": "satellite_recon", "bg": "terrain",
        "items": [
            {"type": "title", "text": "सीमा पर *तनाव* और नियंत्रण रेखा", "box": "neon", "at": "WORD"},
            {"type": "asset", "name": "ASSET_RADAR_DISH", "slot": "a", "at": "WORD"},
            {"type": "asset", "name": "ASSET_MILITARY_CONVOY", "slot": "b", "at": "WORD"},
        ],
    },
    "tactical_briefing": {
        "layout": "tactical_briefing", "bg": "dark_grid",
        "items": [
            {"type": "kicker", "text": "DEFENSE DOSSIER // DECLASSIFIED"},
            {"type": "asset", "name": "ASSET_FIGHTER_JET", "slot": "center", "at": "WORD"},
            {"type": "callout", "text": "रणनीतिक हवाई क्षेत्र और मिसाइल रक्षा दायरा", "slot": "label", "at": "WORD"},
        ],
    },
}

DEFAULT_MENU = {
    "scene": ["high-altitude satellite terrain view of narrow maritime shipping strait between arid rocky coastlines",
              "topographic relief elevation map of contested mountain border with dramatic sunlight ridges",
              "satellite view of strategic deep-water naval port with docking berths and calm dark water",
              "continental satellite overview showing global shipping lanes and maritime navigation corridors",
              "aerial view of military airfield with hardened aircraft shelters in desert terrain",
              "orbital nighttime view of glowing city clusters and dark unlit border exclusion zones"],
    "asset": ["modern commercial container cargo ship loaded with multi-colored freight containers",
              "air surveillance radar dome antenna on tactical mobile chassis",
              "supersonic multirole fighter aircraft seen from dynamic top-down three-quarter angle",
              "tactical military transport helicopter with spinning rotor blades",
              "tactical satellite communication dish with illuminated signal arrays",
              "oil supertanker navigating maritime corridor with clean wake pattern"],
}

PLAN = {
    "beat_s": 1.6,
    "mix": {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05},
    "menu": DEFAULT_MENU,
    "accents": ["tactical orange", "strategic cyan", "conflict crimson"],
}

BEAT_S = 1.5
MIX = {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05}
MENU = DEFAULT_MENU
ACCENTS = ["tactical orange", "strategic cyan", "conflict crimson"]
DESIGN = __doc__
