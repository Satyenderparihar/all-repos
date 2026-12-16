# -*- coding: utf-8 -*-
"""Magnates Media & Financial Empire Style — dark luxury, 24K gold accents, corporate greed, and high-stakes financial intrigue.

Inspired by Magnates Media, ColdFusion, and Patrick Boyle:
- Dark textured obsidian and charcoal backdrops with warm vignette
- 24K specular gold foil and emerald green financial accents
- Wall Street stock market candlestick crash charts and corporate ledgers
- Floating currency notes, gold bars, and classified boardroom dossiers
- Chiaroscuro cinematic lighting on billionaire portraits and corporate headquarters
"""

NAME = "magnates"
ALIASES = ["wealth", "empire", "finance", "billionaire", "scam", "magnates_media", "money", "business"]

_NEG = ("no cartoon, no flat illustration, no childish doodle, no low quality, "
        "no text, no watermark, no logo, no distorted anatomy, no messy frame clutter")

STYLE = {
    "look": {
        "bg": (12, 13, 17), "ink": (245, 242, 235), "muted": (160, 155, 145),
        "accent": (235, 185, 50),          # 24K luxury gold
        "accent2": (35, 205, 120),         # emerald wealth green / bull market
        "accent3": (225, 45, 55),          # financial crash red
        "panel": (18, 20, 26, 245),
        "stamp_color": (235, 185, 50), "string_color": (235, 185, 50),
        "caption": "cinema", "asset_frame": "card", "photo_frame": "polaroid",
        "letterbox": 0.08, "grade": "eq=contrast=1.12:saturation=0.92:gamma=0.95",
        "grain": 3, "vignette": True, "transition": "fade", "camera": "push_in",
        "kicker_prefix": "NET WORTH", "title_font": "display",
        "boxes": ["label", "neon", "pill", "torn"],
    },
    "prompt": {
        "clarity": (
            "cinematic dark luxury aesthetic, high-contrast chiaroscuro lighting, single dominant subject, "
            "opulent boardroom or vault atmosphere, deep shadow negative space for gold financial headline"
        ),
        "medium": "cinematic photoreal film still, shot on 35mm anamorphic prime lens, high-end documentary look",
        "lighting": "dramatic directional rim light, warm golden practical lamps in dark mahogany executive office",
        "palette": "obsidian charcoal, rich mahogany brown, gleaming 24K gold highlights, subtle emerald green tones",
        "camera": {"shot": "low-angle hero shot", "lens": "85mm f/1.4 portrait lens", "angle": "low angle looking up",
                   "movement": "slow theatrical crane descent"},
        "mood": "ruthless corporate power, immense wealth, calculated suspense, empire rise and fall",
        "quality": "photorealistic texture detail, genuine film grain, sharp edge focus",
        "negative": _NEG,
        "asset_medium": "photoreal luxury financial artifact cutout on solid pure magenta background, 24k gold specular reflections",
    },
}

LAYOUTS_16_9 = {
    "titan_spotlight": {
        "tag": (0.06, 0.07, 0.44, 0.05), "title": (0.06, 0.14, 0.44, 0.28),
        "center": (0.52, 0.10, 0.44, 0.65),
    },
    "market_crash": {
        "title": (0.06, 0.08, 0.88, 0.14),
        "a": (0.08, 0.25, 0.40, 0.50), "b": (0.52, 0.25, 0.40, 0.50),
    },
    "ledger_dossier": {
        "tag": (0.06, 0.07, 0.35, 0.05),
        "center": (0.30, 0.14, 0.40, 0.50),
        "label": (0.10, 0.66, 0.80, 0.10),
    },
}

LAYOUTS_9_16 = {
    "titan_spotlight": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "center": (0.10, 0.26, 0.80, 0.44),
    },
    "market_crash": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "a": (0.12, 0.26, 0.76, 0.20), "b": (0.12, 0.48, 0.76, 0.20),
    },
}

DEFAULT_MENU = {
    "scene": ["dimly lit Manhattan billionaire penthouse office overlooking wet night skyline",
              "massive bank vault with towering steel door and golden safety deposit boxes",
              "Wall Street trading floor with plunging red digital stock ticker display",
              "private jet luxury cabin with leather seats and crystal champagne flutes",
              "corporate boardroom with long reflective mahogany table under dramatic spotlight",
              "federal courthouse steps with camera flashes and investigative microphones"],
    "asset": ["dense stack of bundled 100-dollar banknotes bound with bank strap",
              "gleaming 24K pure gold bullion bar stamped 999.9",
              "vintage black rotary telephone with coiled wire",
              "luxury Swiss chronograph watch with gold bezel",
              "confidential offshore banking agreement stamped APPROVED",
              "champagne bottle with popping cork and gold foil"],
}

PLAN = {
    "beat_s": 1.5,
    "mix": {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05},
    "menu": DEFAULT_MENU,
    "accents": ["24K gold", "emerald green", "crash red"],
}

BEAT_S = 1.4
MIX = {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05}
