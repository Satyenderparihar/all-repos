import sys
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
# -*- coding: utf-8 -*-
"""Portfolio Showcase & Developer Resume Reel Engine.

The visual language of viral developer/creator portfolio reels on Instagram, Twitter, and YouTube:
- 3D Glassmorphic floating cards with glowing specular cyan/magenta/gold borders.
- Live typing IDE code terminal with simulated syntax highlighting.
- 3D Floating tech stack badges (Python, Google Flow, Gemini, PyTorch, Docker).
- Kinetic metric counters (152+ Skills, 100% Autopilot, 4K Master Renders).
- High-converting CTA closing deck (GitHub, LinkedIn, Portfolio).
"""

NAME = "portfolio"
ALIASES = ["portfolio_showcase", "dev_portfolio", "resume", "developer_reel", "showcase"]

_NEG = ("no messy backgrounds, no amateur drawings, no watermark, no logo, no low quality, "
        "no blurry text, no 90s clipart, no flat dull graphics")

STYLE = {
    "look": {
        "bg": (10, 13, 20),                # Deep sleek cyber dark
        "ink": (245, 248, 255),            # Crisp silver white
        "accent": (0, 240, 255),           # Electric Cyan
        "secondary": (255, 0, 122),        # Neon Magenta
        "gold": (255, 215, 0),             # 24K Luxury Gold
        "green": (0, 230, 118)             # Terminal Green (Available status)
    },
    "card": {
        "border_width": 3,
        "corner_radius": 28,
        "shadow_blur": 24,
        "rim_highlight": True
    }
}

LAYOUTS = {
    "hero_identity": "Glowing neon avatar/photo left, Name and Title with status badge right",
    "terminal_code": "3D perspective IDE terminal with simulated typing code lines",
    "project_cards_3d": "Floating 3D glass cards with glowing specular borders and metrics",
    "metric_counter": "4 giant animated count-up numbers in 2x2 cyber grid",
    "tech_stack_cloud": "Interactive floating chip badges in 3D parallax"
}

RECIPES = {
    "portfolio": {
        "hero_intro": {
            "layout": "hero_identity",
            "kicker": "AUTONOMOUS AI ARCHITECT // SHOWCASE",
            "title": "SATYANARAYAN VERMA",
            "subtitle": "Lead Autonomous AI Systems & Video Architect",
            "badge": "AVAILABLE FOR ELITE ROLES 🟢",
            "border": "cyan"
        },
        "terminal_showcase": {
            "layout": "terminal_code",
            "file_name": "autonomous_studio_core.py",
            "border": "magenta"
        },
        "impact_metrics": {
            "layout": "metric_counter",
            "kicker": "PROVEN IMPACT // 2026",
            "title": "SCALED AUTONOMOUS PRODUCTION",
            "metrics": ["152+ Skills", "100% Autopilot", "14 Engines", "4K Master"],
            "border": "gold"
        }
    }
}

DESIGN = {
    "portfolio": "3D glassmorphic developer showcase with live IDE typing and kinetic metric counters."
}
