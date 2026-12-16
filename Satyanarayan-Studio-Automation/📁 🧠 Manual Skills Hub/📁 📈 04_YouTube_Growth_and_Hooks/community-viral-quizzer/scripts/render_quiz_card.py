#!/usr/bin/env python3
"""Community Viral Quizzer - YouTube Community Tab Image Quiz & Poll Engine.
Generates high-contrast 1080x1080 square visual quiz cards for YouTube Community Posts
to capture organic feed impressions and drive massive subscriber conversion.
"""
import argparse
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONTS_DIR = Path("/data/user/0/com.termux/files/home/.gemini/config/skills/viral-thumbnail-master/scripts/fonts")


def is_devanagari(text):
    return any('\u0900' <= ch <= '\u097f' for ch in str(text or ""))

def load_font(size: int, text: str = ""):
    candidates = []
    if text and is_devanagari(text):
        candidates.extend([
            Path("/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf"),
            FONTS_DIR / "mukta_Mukta-ExtraBold.ttf",
            FONTS_DIR / "hind_Hind-Bold.ttf",
            Path("/data/user/0/com.termux/files/home/.fonts/hindi/NotoSansDevanagari-VF.ttf")
        ])
    candidates.extend([
        FONTS_DIR / "poppins_Poppins-Bold.ttf",
        Path("/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf"),
        FONTS_DIR / "mukta_Mukta-ExtraBold.ttf"
    ])
    for c in candidates:
        if c.exists():
            try:
                return ImageFont.truetype(str(c), size)
            except Exception:
                pass
    return ImageFont.load_default()


def render_quiz_card(
    question: str,
    options: list,
    out_img: Path,
    badge: str = "SPOT THE TRAP // BRAIN QUIZ"
):
    out_img.parent.mkdir(parents=True, exist_ok=True)
    w, h = 1080, 1080

    # Clean dark modern background with subtle gradient
    img = Image.new("RGB", (w, h), (18, 22, 26))
    draw = ImageDraw.Draw(img)

    font_badge = load_font(32, text=badge)
    font_q = load_font(52, text=question)
    font_opt = load_font(42)

    # Top accent kicker
    draw.rounded_rectangle([60, 60, 520, 120], radius=12, fill=(255, 210, 63))
    draw.text((80, 75), badge, font=font_badge, fill=(15, 15, 18))

    # Main question text with wrapping
    draw.text((60, 180), question, font=font_q, fill=(255, 255, 255))

    # Render 4 option boxes
    letters = ["A", "B", "C", "D"]
    start_y = 360
    box_h = 130
    gap = 35

    for i, opt in enumerate(options[:4]):
        by = start_y + i * (box_h + gap)
        # Background pill
        draw.rounded_rectangle([60, by, w - 60, by + box_h], radius=20, fill=(28, 34, 42), outline=(50, 60, 75), width=2)
        # Option letter badge
        draw.rounded_rectangle([85, by + 25, 165, by + 105], radius=14, fill=(255, 210, 63))
        draw.text((125, by + 42), letters[i], font=load_font(46), fill=(15, 15, 18), anchor="mm")
        # Option text
        draw.text((195, by + 65), opt, font=font_opt, fill=(240, 245, 250), anchor="lm")

    # Bottom footer
    draw.line([(60, 1010), (w - 60, 1010)], fill=(45, 55, 68), width=2)
    draw.text((w // 2, 1040), "VOTE & CHECK PINNED COMMENT FOR THE ANSWER 👇", font=load_font(28), fill=(255, 80, 0), anchor="mm")

    img.save(out_img, quality=95)
    return True


def main():
    parser = argparse.ArgumentParser(description="Community Viral Quizzer")
    parser.add_argument("--q", default="Asli aur Nakli ₹500 ke note me 1 bada farak kya hai?", help="Quiz question")
    parser.add_argument("--options", nargs=4, default=["Security Thread Color Change", "Governor Signature Position", "Blind Mark Shape", "Serial Number Font"], help="4 Options")
    parser.add_argument("--output", type=Path, default=Path("community_quiz_1080x1080.jpg"), help="Output image path")
    args = parser.parse_args()

    print("=" * 65)
    print("🧩 COMMUNITY VIRAL QUIZZER: 1080x1080 SQUARE POST CARD")
    print("=" * 65)
    print(f"Question: \"{args.q}\"")
    print(f"Target: {args.output}")

    render_quiz_card(args.q, args.options, args.output)

    print(f"\n✅ Visual Quiz Post Rendered Successfully!")
    print(f"File: {args.output}")
    print("Upload directly to YouTube Community Tab with Poll mode.")
    print("=" * 65)


if __name__ == "__main__":
    main()
