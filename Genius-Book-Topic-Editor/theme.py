"""
theme.py - Dark obsidian & gold theme configuration for Genius Trading Wallah.
High-DPI aware, crisp fonts, clean contrast.
"""

# Color Palette
BG_DARK = "#0D131A"        # Main window background
BG_PANEL = "#141D26"       # Panels / Cards
BG_INPUT = "#1A2530"       # Text editors, inputs
BG_HIGHLIGHT = "#223140"   # Hover / Active selection
BORDER = "#2B3C4E"         # Subtle borders

# Accent Colors
GOLD = "#C9A227"           # Genius Trading Wallah signature gold
GOLD_LIGHT = "#F4D068"     # Bright gold for highlights
GOLD_MUTED = "#8C711C"     # Border / muted gold
CYAN = "#00E5FF"           # Cyber accent
GREEN = "#00D084"          # Completed / Saved indicator
RED = "#FF5252"            # Alert / Pending indicator
YELLOW = "#FFB300"         # In-progress indicator

# Text Colors
TEXT_PRIMARY = "#FFFFFF"   # Bright white
TEXT_SECONDARY = "#B0BEC5" # Soft silver grey
TEXT_MUTED = "#6C7D8C"     # Muted grey
TEXT_DARK = "#1A1A1A"      # For print/export

# Standard Fonts
FONT_FAMILY = "Segoe UI"
FONT_TITLE = (FONT_FAMILY, 14, "bold")
FONT_SUBTITLE = (FONT_FAMILY, 11, "bold")
FONT_HEADING = (FONT_FAMILY, 12, "bold")
FONT_BODY = (FONT_FAMILY, 10)
FONT_BODY_BOLD = (FONT_FAMILY, 10, "bold")
FONT_SMALL = (FONT_FAMILY, 9)
FONT_MONO = ("Consolas", 10)
FONT_EDITOR = ("Times New Roman", 12)


def apply_theme(root):
    """Configures tkinter and ttk default styles for high-end dark appearance."""
    root.configure(bg=BG_DARK)
    
    # Configure high DPI awareness on Windows if available
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass
