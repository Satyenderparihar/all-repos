# -*- coding: utf-8 -*-
"""Sticker explainer — flat illustrations, retro cut-outs and desk flat-lays (rebuilt from reference frames).

REFERENCES THIS ENGINE IS BUILT AROUND
  * Hindi explainer   China map | pile of coins | England map, each a FLAT vector illustration with a
                      plain dark label underneath ("चीन", "करोड़ों रुपये", "इंग्लैंड"), generous space around
                      them, a warm vignetted paper background and a solid MUSTARD caption plate at the bottom
  * officer + plant   two flat illustrations side by side, labels beneath, the date in the caption plate
  * retro cut-out     a colour halftone portrait with a thick WHITE sticker border on flat green, small
                      sans label top-left ("SMART OBJECTS" / "Retro CutOut Effect")
  * flat-lay desk     green cutting mat, scattered desk objects (keyboard, earbuds, mouse, watch, polaroid
                      camera), BIG colour-block titles in rounded bold type (brown / yellow / white), little
                      stars, an app icon, a cursor, tiny UI toggles

WHAT MAKES IT PROFESSIONAL (and why the old stickman version looked toy-like)
  1. Illustrations are FLAT and unframed; they breathe. Never outline + shadow + tilt + burst on one asset
  2. Every illustration carries a PLAIN label beneath it -- the label is the explanation
  3. The surface is warm paper with a real vignette (or a cutting mat), never a blank fill
  4. Captions are a solid mustard plate with dark ink: legible on anything, no per-word fireworks
  5. Where it pops, it pops with ONE device: a thick white sticker border + colour halftone (retro),
     OR a colour-block title -- not both on the same element
  6. Colour is a small family (terracotta, mustard, brown, cream, one green) used repeatedly
  7. Motion is gentle: rise / pop / snap, with a hand-moved stop-motion boil on cut-outs

ITEM TYPES TO USE
  asset        flat illustration + `label` (plain)         {"type":"asset","name":"map_china","slot":"a","label":"चीन"}
               frame "retro" + halftone "retro" for the white-border sticker pop
  keyword      `box:"block"` rotates brown / yellow / white colour blocks; also sticky, tag, note, plate
  badge        UI chip: play / star / hash / check / bell / mail / search / bolt   {"type":"badge","icon":"play"}
  note, counter, list, callout, stamp, arrow, ransom also work

LAYOUTS (names usable in EDIT.json)
  row2 / row3 / row4   2-4 illustrations side by side, labels beneath (the Hindi explainer)
  retro_hero           title block + label left, large retro sticker right
  flatlay              colour-block titles in the middle, four desk objects in the corners (use bg "mat")
  pop_title            one big colour-block title with a second block beneath

AVOID  crayon scribbles, speech-bubble clutter, red bursts, polaroids, dark backgrounds, per-word karaoke
       captions, mixing a white sticker border with a flat illustration in the same scene
"""

NAME = "sticker"
ALIASES = ["stickman", "stickman_hybrid", "doodle", "whiteboard", "explainer"]

_NEG = ("no photorealism, no photograph, no 3D render, no cinematic lighting, no gradient background, "
        "no cityscape, no text, no letters, no captions, no watermark, no logo, no UI, no frames, no borders, "
        "no drop shadow, no outline glow")

STYLE = {
    "look": {
        # warm paper with a real vignette (edges noticeably darker and browner, as in the reference)
        "bg": (233, 227, 213), "bg_kind": "paper", "vig": 0.30, "vig_tint": (1.0, 0.91, 0.80),
        "ink": (34, 30, 27), "muted": (112, 104, 94),
        "accent": (214, 92, 54),           # terracotta
        "accent2": (240, 168, 0),          # mustard / amber: the caption plate
        "accent3": (46, 120, 196),         # cobalt, sparing
        "panel": (255, 252, 244, 240),
        "stamp_color": (214, 92, 54), "string_color": (34, 30, 27),
        "caption": "plate",
        "asset_frame": "flat", "photo_frame": "retro",
        "label_style": "plain",
        "halftone": False, "photo_halftone": "retro", "dot": 7,
        "title_font": "round", "big_font": "round",
        "doodles": False, "jitter": False, "ground": False,
        "letterbox": 0.0, "grade": "eq=saturation=1.06", "grain": 0, "vignette": False,
        "transition": "slide", "camera": "drift", "paper": True,
        "kicker_prefix": "",
        # colour-block palette (flat-lay titles): brown/white, yellow/brown, white/brown, black/yellow
        "blocks": [((94, 58, 36), (255, 255, 255)), ((255, 228, 0), (94, 58, 36)),
                   ((255, 255, 255), (94, 58, 36)), ((24, 22, 20), (255, 228, 0))],
        "boxes": ["block", "sticky", "tag", "note", "plate"],
    },
    "prompt": {
        "clarity": (
            "ONE flat vector illustration of a single subject, clean confident shapes with a thin dark outline, "
            "limited muted palette (terracotta, mustard, olive, cream, brown), subtle paper-print texture, "
            "completely isolated with generous empty margin, readable at thumbnail size"
        ),
        "medium": "flat vector illustration, editorial explainer style, subtle risograph texture",
        "lighting": "flat even colour, no cast shadows, no gradients",
        "palette": "terracotta, mustard yellow, olive green, warm brown, cream; muted vintage tones",
        "camera": {"shot": "centred hero shot", "lens": "flat 2D illustration", "angle": "straight-on",
                   "movement": "none"},
        "mood": "friendly, clear, trustworthy",
        "quality": "clean vector edges, flat colour fills, fine print grain, instantly readable",
        "negative": _NEG,
        "asset_medium": "flat vector illustration with a thin dark outline and muted vintage colours",
    },
}

CENTERED = {"row2", "row3", "row4", "flatlay", "pop_title"}

LAYOUTS_16_9 = {
    # the Hindi explainer: illustrations in a row, label beneath each (asset `label`)
    "row2": {
        "tag": (0.06, 0.07, 0.88, 0.04), "title": (0.06, 0.11, 0.88, 0.12),
        "a": (0.12, 0.26, 0.34, 0.49), "b": (0.54, 0.26, 0.34, 0.49),
    },
    "row3": {
        "tag": (0.06, 0.07, 0.88, 0.04), "title": (0.06, 0.11, 0.88, 0.12),
        "a": (0.05, 0.26, 0.28, 0.49), "b": (0.36, 0.26, 0.28, 0.49), "c": (0.67, 0.26, 0.28, 0.49),
    },
    "row4": {
        "tag": (0.06, 0.07, 0.88, 0.04), "title": (0.06, 0.11, 0.88, 0.12),
        "a": (0.03, 0.26, 0.21, 0.49), "b": (0.27, 0.26, 0.21, 0.49),
        "c": (0.51, 0.26, 0.21, 0.49), "d": (0.75, 0.26, 0.21, 0.49),
    },
    # retro cut-out: text block left, big sticker right
    "retro_hero": {
        "tag": (0.06, 0.09, 0.30, 0.04), "title": (0.06, 0.15, 0.36, 0.30),
        "label": (0.06, 0.48, 0.36, 0.08),
        "center": (0.46, 0.06, 0.50, 0.70),
    },
    # desk flat-lay (bg "mat"): colour-block titles centre, objects in the corners, tiny badges
    "flatlay": {
        "a": (0.03, 0.05, 0.19, 0.31), "b": (0.78, 0.05, 0.19, 0.31),
        "c": (0.03, 0.42, 0.19, 0.31), "d": (0.78, 0.42, 0.19, 0.31),
        "title": (0.25, 0.10, 0.50, 0.20), "l1": (0.25, 0.34, 0.50, 0.12), "r1": (0.25, 0.49, 0.50, 0.12),
        "e": (0.24, 0.64, 0.09, 0.10), "f": (0.67, 0.64, 0.09, 0.10),
    },
    "pop_title": {
        "tag": (0.12, 0.20, 0.76, 0.04), "title": (0.12, 0.26, 0.76, 0.26), "l1": (0.12, 0.56, 0.76, 0.14),
    },
}
LAYOUTS_9_16 = {
    "row2": {
        "tag": (0.07, 0.07, 0.86, 0.03), "title": (0.07, 0.105, 0.86, 0.10),
        "a": (0.10, 0.23, 0.80, 0.21), "b": (0.10, 0.46, 0.80, 0.21),
    },
    "row3": {
        "tag": (0.07, 0.07, 0.86, 0.03), "title": (0.07, 0.105, 0.86, 0.10),
        "a": (0.18, 0.21, 0.64, 0.145), "b": (0.18, 0.37, 0.64, 0.145), "c": (0.18, 0.53, 0.64, 0.145),
    },
    "row4": {
        "tag": (0.07, 0.07, 0.86, 0.03), "title": (0.07, 0.105, 0.86, 0.09),
        "a": (0.04, 0.22, 0.44, 0.20), "b": (0.52, 0.22, 0.44, 0.20),
        "c": (0.04, 0.44, 0.44, 0.20), "d": (0.52, 0.44, 0.44, 0.20),
    },
    "retro_hero": {
        "tag": (0.07, 0.08, 0.86, 0.03), "title": (0.07, 0.12, 0.86, 0.12),
        "label": (0.07, 0.25, 0.86, 0.04), "center": (0.10, 0.31, 0.80, 0.37),
    },
    "flatlay": {
        "a": (0.03, 0.07, 0.34, 0.17), "b": (0.63, 0.07, 0.34, 0.17),
        "title": (0.08, 0.28, 0.84, 0.13), "l1": (0.08, 0.43, 0.84, 0.10),
        "c": (0.03, 0.56, 0.30, 0.12), "d": (0.67, 0.56, 0.30, 0.12),
    },
    "pop_title": {
        "tag": (0.08, 0.22, 0.84, 0.03), "title": (0.08, 0.27, 0.84, 0.20), "l1": (0.08, 0.50, 0.84, 0.10),
    },
}

RECIPES = {
    # the Hindi explainer: three flat illustrations, plain labels, mustard caption plate
    "row3_labels": {
        "layout": "row3", "bg": "paper",
        "items": [
            {"type": "asset", "name": "map_china", "slot": "a", "label": "चीन", "at": "WORD"},
            {"type": "asset", "name": "coins", "slot": "b", "label": "करोड़ों रुपये", "at": "WORD"},
            {"type": "asset", "name": "map_england", "slot": "c", "label": "इंग्लैंड", "at": "WORD"},
        ],
    },
    # officer + plant: two illustrations, date goes in the caption
    "row2_labels": {
        "layout": "row2", "bg": "paper",
        "items": [
            {"type": "asset", "name": "officer", "slot": "a", "label": "ब्रिटिश अफ़सर", "at": "WORD"},
            {"type": "asset", "name": "tea_plant", "slot": "b", "label": "जंगली चाय का पौधा", "at": "WORD"},
        ],
    },
    # retro sticker pop: title block + label left, white-border colour-halftone cut-out right
    "retro_hero": {
        "layout": "retro_hero", "bg": "mat",
        "items": [
            {"type": "kicker", "text": "SMART OBJECTS"},
            {"type": "title", "text": "रेट्रो *कटआउट*", "at": "WORD"},
            {"type": "asset", "name": "CUTOUT_PORTRAIT", "slot": "center", "frame": "retro", "halftone": "retro", "at": "WORD"},
        ],
    },
    # desk flat-lay: colour-block titles + corner objects + stars/icon badges
    "flatlay_desk": {
        "layout": "flatlay", "bg": "mat",
        "items": [
            {"type": "asset", "name": "OBJ_KEYBOARD", "slot": "a", "frame": "cutout", "at": "WORD"},
            {"type": "asset", "name": "OBJ_CAMERA", "slot": "b", "frame": "cutout", "at": "WORD"},
            {"type": "asset", "name": "OBJ_MOUSE", "slot": "c", "frame": "cutout", "at": "WORD"},
            {"type": "asset", "name": "OBJ_WATCH", "slot": "d", "frame": "cutout", "at": "WORD"},
            {"type": "keyword", "text": "क्रिएटिव", "box": "block", "slot": "title", "at": "WORD"},
            {"type": "keyword", "text": "ब्लॉक", "box": "block", "slot": "l1", "at": "WORD"},
            {"type": "keyword", "text": "वॉचलिस्ट", "box": "block", "slot": "r1", "at": "WORD"},
            {"type": "badge", "icon": "play", "color": "accent", "shape": "square", "slot": "e", "at": "WORD"},
            {"type": "badge", "icon": "star", "color": "accent2", "slot": "f", "at": "WORD"},
        ],
    },
    "pop_title": {
        "layout": "pop_title", "bg": "kraft",
        "items": [
            {"type": "kicker", "text": "सवाल"},
            {"type": "keyword", "text": "चाय का सोर्स", "box": "block", "slot": "title", "at": "WORD"},
            {"type": "keyword", "text": "चीन से इंग्लैंड तक", "box": "block", "slot": "l1", "at": "WORD"},
        ],
    },
}

EXAMPLES = [
    "flat illustrations with plain labels: RECIPES['row3_labels'] / ['row2_labels']",
    "retro white-border sticker: RECIPES['retro_hero']",
    "desk flat-lay with colour-block titles: RECIPES['flatlay_desk']",
    "one big colour-block title: RECIPES['pop_title']",
]

# ---- asset plan: high-density stickman/sticker explainer (fresh beat every 1.2-1.6s) -------------------
BEAT_S = 1.6
MIX = {"scene": 0.05, "asset": 0.80, "reuse": 0.05, "text": 0.10}
MENU = {
    "scene": [],
    "asset": ["map or country shape", "a pile of money / coins / goods", "a person in profession dress (officer, farmer, trader)",
              "plant or crop", "ship / train / vehicle", "building / fort / factory", "document / treaty / ledger",
              "tool or machine", "weapon (cannon, rifle)", "food / drink / product", "animal", "symbol / flag"],
}
ACCENTS = ["terracotta dominant", "mustard dominant", "olive green dominant", "brown dominant"]

DESIGN = __doc__
