import sys
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
# -*- coding: utf-8 -*-
"""Financial Heist & Cash Burn — high-stakes financial exposé & scam documentary engine.

The visual language of Netflix's "Bad Boy Billionaires: India", "Madoff: The Monster of Wall Street",
"Scam 1992: The Harshad Mehta Story", "Dirty Money", "The Big Short", and "Inside Job".
Deep obsidian trading floor backgrounds, cascading red debit ledgers, live cash burn counters,
crashing Japanese candlestick charts, SWIFT wire route flows, gold bullion vaults, forged bank receipts,
and confidential forensic audit stamps.

WHAT MAKES IT WORK
  * Cinema-wide letterbox (6.5%) with a dark carbon/obsidian trading floor atmosphere
  * Terminal green (+profit/liquidity) vs. Blood/Debit red (-loss/scam/fraud) color contrast
  * Real-time cash loss counter HUDs (₹ crore / $ billion burn tickers) as signature visual heroes
  * Redaction bars sliding off bank account numbers and offshore shell company names
  * Forensic audit stamps: "DEFAULTED", "FROZEN", "SEIZED", "SWIFT BREACH", "LOAN FRAUD"
  * High-stakes imagery: dark trading desks, multi-monitor glowing charts, Swiss vaults, luxury jets, forged cheques

ESSENTIAL ELEMENTS
  kicker        audit tag: "FINANCIAL AUDIT // SCAM DOSSIER #1992"
  title         bold claim with one *word* in debit-red or 24K-gold
  counter       live cash burn counter (counting up or plunging down in ₹ or $)
  candlestick   crashing financial chart with red down-trend arrows
  swift_flow    wire transfer cascade (origin bank -> offshore shell -> swiss account)
  stamp         FROZEN / DEFAULTED / SEIZED / AUDIT FAILED (rubber stamp max 2 per video)
  photo         high-contrast financial dossier card / forensic bank receipt exhibit
  redact        sliding censor bar hiding offshore tax haven names or shell accounts
  callout       tag pointing to forged signature or missing collateral

LAYOUTS unique to this style
  cash_hero          giant live ticking cash loss counter centred on screen
  candlestick_crash  split-screen: plunging market chart left, forensic suspect dossier right
  swift_cascade      wire transfer route from public bank to offshore shell accounts
  vault_breach       luxury asset / bullion vault photo left, fraud breakdown right
  ledger_breakdown   3-tier cascading debt & default stats

IMAGE PROMPTS come out as cinematic high-stakes financial thriller photography:
dark multi-screen trading desks, glowing Bloomberg terminals with red candle charts,
bank vault interiors with stacks of currency, corporate glass towers in night rain,
dramatic directional rim lighting, 35mm anamorphic lens, 8K photorealism.
"""

NAME = "financial_heist"
ALIASES = ["heist", "cash_burn", "scam", "financial", "fraud"]

_NEG = ("no text, no letters, no captions, no watermark, no logo, no signature, no UI, "
        "no borders, no frames, no split screen, no collage, no cartoon, no cute doodles, "
        "no neon purple")

STYLE = {
    "look": {
        "bg": (8, 10, 15),                 # deep obsidian trading floor dark
        "ink": (240, 243, 248),             # crisp bond-paper silver white
        "muted": (130, 138, 150),           # ledger slate grey
        "accent": (255, 43, 69),            # debit alert blood red
        "accent2": (0, 230, 118),           # terminal green (liquidity / money)
        "accent3": (255, 215, 0),           # 24K specular bullion gold
        "panel": (13, 17, 26, 230),         # translucent dark ledger card
        "stamp_color": (255, 43, 69),       # heavy debit red ink
        "string_color": (255, 43, 69),      # financial connection thread
        "caption": "cinema",                # cinema plate with gold/red highlight
        "asset_frame": "clean",             # clean dark edges
        "photo_frame": "card",              # luxury dossier card frame
        "letterbox": 0.065,                 # cinematic widescreen
        "grade": "eq=contrast=1.12:saturation=0.94:gamma=0.96",
        "grain": 3,                         # 35mm thriller film grain
        "vignette": True,
        "transition": "dip",                # dramatic dip-to-black between reveals
        "camera": "push_in",                # relentless investigative camera move
        "kicker_prefix": "SCAM FILE",
        "title_font": "display",
        "boxes": ["label", "redact_box", "torn", "marker", "neon"],
    },
    "prompt": {
        "clarity": (
            "ONE dominant focal subject, dark obsidian negative space on one side for bold Hindi headline, "
            "cinematic low-key practical lighting, glowing terminal screens with red financial candlesticks, "
            "stacks of fresh banknote bundles or bank vault steel door, sharp focus, 35mm anamorphic thriller style"
        ),
        "medium": "cinematic photoreal financial thriller still, 35mm anamorphic film, corporate espionage mood",
        "lighting": "low-key chiaroscuro, glowing monitor green/red practical rim light, volumetric haze",
        "palette": "dark obsidian, cold slate blue shadows, terminal green liquidity highlights, debit blood red alerts",
        "camera": {"shot": "wide establishing shot", "lens": "35mm anamorphic", "angle": "slight low-angle hero",
                   "movement": "slow relentless dolly push-in"},
        "mood": "tense, suspenseful, high-stakes financial conspiracy",
        "quality": "ultra sharp, 8K resolution, cinematic color grade, high micro-contrast",
        "negative": _NEG,
        "asset_medium": "photoreal evidence prop photograph on dark graphite surface",
    },
}

# ---- Layouts 16:9 Landscape ------------------------------------------------
LAYOUTS_16_9 = {
    # Giant live ticking cash burn counter
    "cash_hero": {
        "tag": (0.10, 0.12, 0.80, 0.05),
        "title": (0.10, 0.18, 0.80, 0.12),
        "counter": (0.10, 0.32, 0.80, 0.34),   # massive ₹ / $ number
        "lower": (0.10, 0.68, 0.80, 0.08),     # "TOTAL CASH BURNED"
    },
    # Candlestick crash chart left, suspect card right
    "candlestick_crash": {
        "tag": (0.06, 0.08, 0.88, 0.045),
        "title": (0.06, 0.13, 0.88, 0.10),
        "chart": (0.06, 0.25, 0.44, 0.42),    # chart graphic / crash
        "suspect": (0.54, 0.25, 0.40, 0.42),  # suspect photo / dossier
        "la": (0.06, 0.69, 0.44, 0.07),
        "lb": (0.54, 0.69, 0.40, 0.07),
    },
    # SWIFT wire transfer cascade (origin -> shell -> offshore)
    "swift_cascade": {
        "tag": (0.06, 0.08, 0.88, 0.045),
        "title": (0.06, 0.13, 0.88, 0.10),
        "bank_a": (0.06, 0.26, 0.26, 0.44),
        "arrow": (0.34, 0.42, 0.08, 0.12),
        "shell_co": (0.44, 0.26, 0.26, 0.44),
        "offshore": (0.72, 0.26, 0.24, 0.44),
    },
    # Vault breach: photo left, audit forensic cards right
    "vault_breach": {
        "tag": (0.52, 0.10, 0.42, 0.045),
        "title": (0.52, 0.15, 0.42, 0.12),
        "list": (0.52, 0.29, 0.42, 0.45),
        "photo": (0.06, 0.10, 0.42, 0.66),
    },
}

# ---- Layouts 9:16 Vertical Mobile ------------------------------------------
LAYOUTS_9_16 = {
    "cash_hero": {
        "tag": (0.08, 0.14, 0.84, 0.03),
        "title": (0.08, 0.18, 0.84, 0.08),
        "counter": (0.08, 0.28, 0.84, 0.28),
        "lower": (0.08, 0.58, 0.84, 0.06),
    },
    "candlestick_crash": {
        "tag": (0.07, 0.09, 0.86, 0.03),
        "title": (0.07, 0.125, 0.86, 0.08),
        "chart": (0.06, 0.22, 0.88, 0.23),
        "suspect": (0.06, 0.46, 0.88, 0.22),
    },
    "swift_cascade": {
        "tag": (0.07, 0.08, 0.86, 0.03),
        "title": (0.07, 0.115, 0.86, 0.08),
        "a": (0.06, 0.22, 0.88, 0.14),
        "b": (0.06, 0.38, 0.88, 0.14),
        "c": (0.06, 0.54, 0.88, 0.14),
    },
    "vault_breach": {
        "tag": (0.07, 0.08, 0.86, 0.03),
        "title": (0.07, 0.115, 0.86, 0.08),
        "photo": (0.06, 0.21, 0.88, 0.25),
        "list": (0.06, 0.48, 0.88, 0.20),
    },
}

# ---- Idiomatic scene templates (paste into EDIT.json) -----------------------
RECIPES = {
    "live_cash_burn": {
        "layout": "cash_hero", "bg": "dark", "camera": "push_in",
        "items": [
            {"type": "kicker", "text": "SCAM FILE // TOTAL CASH DRAIN"},
            {"type": "title", "text": "जनता का *पैसा* ग़ायब"},
            {"type": "counter", "from": 0, "to": 11400, "prefix": "₹", "suffix": " Cr", "at": "WORD", "dur": 1.8, "slot": "counter"},
            {"type": "lower_third", "text": "TOTAL ESTIMATED DEFICIT", "sub": "Punjab National Bank SWIFT Fraud", "slot": "lower"},
            {"type": "stamp", "text": "DEFAULTED", "design": "rubber", "color": (255, 43, 69), "at": "CLIMAX"},
        ],
    },
    "candlestick_crash": {
        "layout": "candlestick_crash", "bg": "dark", "camera": "drift",
        "items": [
            {"type": "kicker", "text": "MARKET MANIPULATION"},
            {"type": "title", "text": "शेयर बाज़ार में *भूचाल*"},
            {"type": "photo", "src": "chart_crash.png", "slot": "chart", "frame": "card"},
            {"type": "photo", "src": "suspect_dossier.png", "slot": "suspect", "frame": "card"},
            {"type": "stamp", "text": "FROZEN", "design": "rubber", "color": (255, 43, 69), "at": "WORD_CRASH"},
        ],
    },
    "swift_wire_heist": {
        "layout": "swift_cascade", "bg": "dark",
        "items": [
            {"type": "kicker", "text": "THE MONEY TRAIL"},
            {"type": "title", "text": "बिना एंट्री *विदेश* ट्रांसफर"},
            {"type": "lower_third", "text": "ORIGIN: Brady House PNB", "slot": "a"},
            {"type": "lower_third", "text": "OFFSHORE: Dubai Shell Co", "slot": "b"},
            {"type": "lower_third", "text": "DESTINATION: Swiss Private Bank", "slot": "c"},
        ],
    },
}

EXAMPLES = [
    "see RECIPES['live_cash_burn'] for the signature crore/dollar burn counter",
    "see RECIPES['candlestick_crash'] for market crash + suspect dossier layout",
    "see RECIPES['swift_wire_heist'] for money trail routing layout",
]

# ---- Asset plan: fast-paced thriller, high visual turnover -----------------
BEAT_S = 1.6
MIX = {"scene": 0.35, "asset": 0.45, "reuse": 0.05, "text": 0.15}
MENU = {
    "scene": [
        "dark Wall Street trading floor with red monitors",
        "heavy bank vault steel door open with gold bars",
        "luxury private jet on dark tarmac in night rain",
        "corporate boardroom glass table with scattered files",
        "interrogation desk with forensic financial audit dossiers",
        "neon financial ticker reflection on wet glass pavement",
    ],
    "asset": [
        "forged bank cheque / letter of undertaking (LOU)",
        "stack of ₹2000 or $100 currency bundles wrapped in straps",
        "gold bullion ingot with purity serial number stamp",
        "seized passport with red travel ban stamp",
        "luxury diamond necklace under dramatic spot lighting",
        "forensic audit folder with sliding black redaction tape",
        "police arrest warrant / court notice document",
    ],
}
ACCENTS = ["debit blood red alert", "terminal liquidity green", "specular 24K bullion gold", "dark carbon vault"]

DESIGN = __doc__
