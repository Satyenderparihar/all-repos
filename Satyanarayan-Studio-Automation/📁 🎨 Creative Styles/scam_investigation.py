# -*- coding: utf-8 -*-
"""Coffeezilla & Financial Fraud / Scammed Style — cyber scam investigations, leaked DMs, crypto rug pulls, and fake gurus.

Inspired by Coffeezilla, Jim Browning, Spencer Cornelia, and Scam 1992:
- Dark cyber slate and digital glitch scanline backgrounds with red chromatic aberration
- Glowing Caution Warning Yellow, Cyber Alert Crimson, and Terminal Phishing Green
- Leaked dark-mode Telegram/Discord chats, fraudulent bank wire transfers, and disappearing crypto balances
- Red warning stamps: SCAM ALERT, FRAUD DETECTED, RUG PULL, PONZI SCHEME, BUSTED
- Burner phones, cold crypto wallets, fake offshore shell companies, and counterfeit wealth props
"""

NAME = "scam"
ALIASES = ["scammed", "fraud", "coffeezilla", "ponzi", "cyber_crime", "rugpull", "fake_guru", "crypto_scam"]

_NEG = ("no cheerful cartoon, no childish doodle, no low-res blurry screens, "
        "no messy text, no watermark, no logo, no distorted anatomy, no happy smiling faces")

STYLE = {
    "look": {
        "bg": (11, 13, 18), "ink": (245, 248, 252), "muted": (150, 155, 170),
        "accent": (235, 35, 45),           # cyber scam red / alert
        "accent2": (255, 205, 15),         # caution warning yellow
        "accent3": (0, 230, 140),          # deceptive terminal green / fake profit
        "panel": (18, 22, 30, 245),
        "stamp_color": (235, 35, 45), "string_color": (255, 205, 15),
        "caption": "box", "asset_frame": "card", "photo_frame": "polaroid",
        "letterbox": 0.05, "grade": "eq=contrast=1.16:saturation=1.10:gamma=0.94",
        "grain": 2, "vignette": True, "transition": "glitch", "camera": "punch_in",
        "kicker_prefix": "SCAM ALERT", "title_font": "display",
        "boxes": ["neon", "pill", "label", "torn"],
    },
    "prompt": {
        "clarity": (
            "cinematic investigative cyber crime aesthetic, moody terminal desk with multi-monitor glowing screens, "
            "discord chats and financial charts, high-contrast dark atmosphere, deep shadow negative space for warning headline"
        ),
        "medium": "cinematic photoreal film still, shot on 35mm lens, investigative documentary journalism look",
        "lighting": "intense cold blue and neon red monitor glow reflecting across dark surfaces, high dramatic contrast",
        "palette": "dark terminal slate #0B0D12, warning crimson #EB232D, caution amber-yellow #FFCD0F, digital cyber glow",
        "camera": {"shot": "Dutch-angle investigative close-up", "lens": "35mm anamorphic prime lens",
                   "angle": "tense low-angle perspective", "movement": "rapid forensic punch-in"},
        "mood": "forensic deception, high-stakes internet detective investigation, unmasked greed, urgent warning",
        "quality": "crisp screen reflection textures, authentic digital grain, tack-sharp edge contrast",
        "negative": _NEG,
        "asset_medium": "photoreal cyber fraud artifact or suspicious evidence cutout on solid pure magenta background, razor sharp outlines",
    },
}

LAYOUTS_16_9 = {
    "fraud_exposure": {
        "tag": (0.06, 0.07, 0.44, 0.05), "title": (0.06, 0.14, 0.44, 0.28),
        "center": (0.52, 0.10, 0.44, 0.65),
    },
    "chat_leak_duo": {
        "title": (0.06, 0.08, 0.88, 0.14),
        "a": (0.08, 0.25, 0.40, 0.50), "b": (0.52, 0.25, 0.40, 0.50),
    },
    "ledger_drain": {
        "tag": (0.06, 0.07, 0.35, 0.05),
        "center": (0.30, 0.14, 0.40, 0.50),
        "label": (0.10, 0.66, 0.80, 0.10),
    },
}

LAYOUTS_9_16 = {
    "fraud_exposure": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "center": (0.10, 0.26, 0.80, 0.44),
    },
    "chat_leak_duo": {
        "tag": (0.08, 0.08, 0.84, 0.04), "title": (0.08, 0.13, 0.84, 0.12),
        "a": (0.12, 0.26, 0.76, 0.20), "b": (0.12, 0.48, 0.76, 0.20),
    },
}

RECIPES = {
    "rugpull_alert": {
        "layout": "fraud_exposure", "bg": "cyber_dark",
        "items": [
            {"type": "kicker", "text": "RUG PULL // ₹500 CRORE DRAINED"},
            {"type": "title", "text": "रातों-रात गायब हुआ सारा *पैसा*", "box": "neon", "at": "WORD"},
            {"type": "asset", "name": "ASSET_CRYPTO_HARDWARE_WALLET", "slot": "center", "at": "WORD"},
        ],
    },
    "fake_guru_expose": {
        "layout": "chat_leak_duo", "bg": "terminal_dark",
        "items": [
            {"type": "title", "text": "फेक गुरु का *सीक्रेट* टेलीग्राम चैट लीक", "box": "strip", "at": "WORD"},
            {"type": "asset", "name": "ASSET_SMARTPHONE_LEAKED_CHAT", "slot": "a", "at": "WORD"},
            {"type": "asset", "name": "ASSET_COUNTERFEIT_LUXURY_WATCH", "slot": "b", "at": "WORD"},
        ],
    },
    "wire_transfer_heist": {
        "layout": "ledger_drain", "bg": "matrix_slate",
        "items": [
            {"type": "kicker", "text": "EVIDENCE // OFFSHORE SHELL COMPANY"},
            {"type": "asset", "name": "ASSET_FRAUDULENT_BANK_RECEIPT", "slot": "center", "at": "WORD"},
            {"type": "callout", "text": "फर्जी बैंक खातों से विदेशी शैल कंपनियों में ट्रांसफर", "slot": "label", "at": "WORD"},
        ],
    },
}

DEFAULT_MENU = {
    "scene": ["dark cyber crime room with multiple glowing computer monitors showing falling red crypto charts",
              "investigative detective desk with leaked Discord chats, USB drives, and marked bank statements",
              "underground illegal call center with rows of empty headsets and glowing phishing scripts",
              "glitched ATM terminal displaying zero balance error screen in dark alley",
              "extravagant Dubai luxury penthouse with rented sports car and fake award trophies",
              "police cyber forensics laboratory with seized hard drives and evidence tag bags"],
    "asset": ["sleek hardware cryptocurrency ledger wallet with glowing OLED display",
              "dark smartphone displaying leaked encrypted Telegram group chat with red circles",
              "counterfeit gold luxury watch with microscopic fake logo flaws",
              "offshore company registration certificate stamped SHELL ENTITY in red ink",
              "burner flip phone next to scattered anonymous prepaid SIM cards",
              "bank wire transfer confirmation paper with handwritten forensic red arrows"],
}

PLAN = {
    "beat_s": 1.5,
    "mix": {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05},
    "menu": DEFAULT_MENU,
    "accents": ["cyber red", "warning yellow", "terminal green"],
}

BEAT_S = 1.4
MIX = {"scene": 0.50, "asset": 0.40, "reuse": 0.05, "text": 0.05}
MENU = DEFAULT_MENU
ACCENTS = ["cyber red", "warning yellow", "terminal green"]
DESIGN = __doc__
