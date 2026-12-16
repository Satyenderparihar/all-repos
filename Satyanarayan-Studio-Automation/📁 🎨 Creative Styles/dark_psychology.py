# -*- coding: utf-8 -*-
"""Dark Psychology & Stoic Mind Style — chiaroscuro marble statues, psychological tension, and cognitive paradoxes.

Inspired by Pursuit of Wonder, Einzelgänger, Modern Stoic, and Robert Greene (48 Laws of Power):
- Deep obsidian and charcoal backdrops with chiaroscuro rim lighting
- Classical Greco-Roman marble sculptures (Marcus Aurelius, Seneca, Thinker) with expressive shadows
- High-contrast crimson tension and antique gold revelation accents
- Chessboards, ticking pocket watches, synaptic networks, and cognitive mirror traps
- Poetic, cerebral, and contemplative pacing
"""

NAME = "dark_psychology"
ALIASES = ["psychology", "stoic", "mind", "manipulation", "philosophy", "dark_mind", "psych"]

_NEG = ("no cartoon, no flat doodle, no childish sketch, no oversaturated pop colors, "
        "no messy text, no watermark, no logo, no distorted anatomy, no cheerful comedy")

STYLE = {
    "look": {
        "bg": (10, 10, 14), "ink": (245, 242, 238), "muted": (155, 150, 145),
        "accent": (225, 40, 50),           # dark crimson tension
        "accent2": (220, 180, 80),         # antique stoic gold / revelation
        "accent3": (100, 180, 240),        # introspective cool blue
        "panel": (16, 17, 24, 245),
        "stamp_color": (225, 40, 50), "string_color": (220, 180, 80),
        "caption": "cinema", "asset_frame": "card", "photo_frame": "card",
        "letterbox": 0.08, "grade": "eq=contrast=1.18:saturation=0.88:gamma=0.94",
        "grain": 4, "vignette": True, "transition": "fade", "camera": "drift",
        "kicker_prefix": "COGNITIVE BIAS", "title_font": "display",
        "boxes": ["label", "neon", "pill", "torn"],
    },
    "prompt": {
        "clarity": (
            "cinematic chiaroscuro aesthetic, heavy Caravaggio shadows, classical Greco-Roman marble statue portrait, "
            "moody introspective atmosphere, wide negative space in deep shadow for cerebral psychological typography"
        ),
        "medium": "cinematic photoreal film still, shot on 85mm f/1.2 portrait lens, deep depth of field, chiaroscuro fine art",
        "lighting": "dramatic single-source directional key light casting deep sculptured shadows across marble contours",
        "palette": "obsidian black, cool sculpted marble ivory, deep crimson #E12832, antique gold highlights #DCB450",
        "camera": {"shot": "intimate psychological close-up portrait", "lens": "85mm prime lens",
                   "angle": "eye-level introspective Dutch tilt", "movement": "imperceptible slow camera push-in"},
        "mood": "introspective, hauntingly wise, stoic discipline, dark psychological depth, philosophical revelation",
        "quality": "subtle marble micro-textures, authentic film grain, tack-sharp edge contrast",
        "negative": _NEG,
        "asset_medium": "photoreal classical marble sculpture or psychological artifact cutout on solid pure magenta background, dramatic rim light",
    },
}

LAYOUTS_16_9 = {
    "stoic_portrait": {
        "tag": (0.06, 0.07, 0.44, 0.05), "title": (0.06, 0.14, 0.44, 0.28),
        "center": (0.52, 0.10, 0.44, 0.65),
    },
    "paradox_dilemma": {
        "title": (0.06, 0.08, 0.88, 0.14),
        "a": (0.08, 0.25, 0.40, 0.50), "b": (0.52, 0.25, 0.40, 0.50),
    },
    "cognitive_trap": {
        "tag": (0.06, 0.07, 0.35, 0.05),
        "center": (0.30, 0.14, 0.40, 0.50),
        "label": (0.10, 0.66, 0.80, 0.10),
    },
}

LAYOUTS_9_16 = {
    "stoic_portrait": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "center": (0.10, 0.26, 0.80, 0.44),
    },
    "paradox_dilemma": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "a": (0.12, 0.26, 0.76, 0.20), "b": (0.12, 0.48, 0.76, 0.20),
    },
}

RECIPES = {
    "stoic_revelation": {
        "layout": "stoic_portrait", "bg": "shadow_wall",
        "items": [
            {"type": "kicker", "text": "THE STOIC PARADOX // RULE #01"},
            {"type": "title", "text": "जो आपके बस में नहीं, उसे *छोड़ना* सीखें", "box": "strip", "at": "WORD"},
            {"type": "asset", "name": "ASSET_MARCUS_AURELIUS_BUST", "slot": "center", "at": "WORD"},
        ],
    },
    "mind_trap": {
        "layout": "paradox_dilemma", "bg": "dark_void",
        "items": [
            {"type": "title", "text": "भावनाओं का *जाल* या तार्किक निर्णय?", "box": "neon", "at": "WORD"},
            {"type": "asset", "name": "ASSET_WHITE_CHESS_KING", "slot": "a", "at": "WORD"},
            {"type": "asset", "name": "ASSET_BLACK_CHESS_QUEEN", "slot": "b", "at": "WORD"},
        ],
    },
    "cognitive_chess": {
        "layout": "cognitive_trap", "bg": "chiaroscuro",
        "items": [
            {"type": "kicker", "text": "48 LAWS OF POWER // LAW 15"},
            {"type": "asset", "name": "ASSET_ANTIQUE_HOURGLASS", "slot": "center", "at": "WORD"},
            {"type": "callout", "text": "समय और मौन की शक्ति किसी भी तर्क से बड़ी है", "slot": "label", "at": "WORD"},
        ],
    },
}

DEFAULT_MENU = {
    "scene": ["classical marble philosopher study bathed in single dramatic shaft of warm afternoon light",
              "minimalist dark obsidian hall with highly reflective black floor and solitary chess board",
              "chiaroscuro textured dark wall with deep vignette and dramatic side rim light",
              "ancient Greek temple colonnade at dusk with long dramatic shadows stretching across stone pavers",
              "abstract dark brain neural synapse network with subtle glowing golden thought pathways",
              "dramatic rain-streaked dark window with blurry city lights and solitary reflective figure silhouette"],
    "asset": ["classical Roman marble bust of Marcus Aurelius with weathered texture and sharp chiselled features",
              "intricate carved obsidian chess king piece standing solitary with rim backlight",
              "vintage ornate brass pocket watch with cracked glass and exposed intricate gears",
              "classical Greek drama tragedy mask sculpted from white marble with deep hollow eyes",
              "antique hourglass with falling golden sand against dark backdrop",
              "anatomical human heart sculpted in pure translucent white marble"],
}

PLAN = {
    "beat_s": 1.7,
    "mix": {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05},
    "menu": DEFAULT_MENU,
    "accents": ["crimson tension", "antique stoic gold", "introspective blue"],
}

BEAT_S = 1.6
MIX = {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05}
MENU = DEFAULT_MENU
ACCENTS = ["crimson tension", "antique stoic gold", "introspective blue"]
DESIGN = __doc__
