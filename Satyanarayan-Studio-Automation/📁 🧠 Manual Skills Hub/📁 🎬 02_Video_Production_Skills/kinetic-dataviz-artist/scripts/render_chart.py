#!/usr/bin/env python3
"""Kinetic Data-Viz Artist - Animated Chart, Counter & Compounding Curve Engine.
Renders broadcast-quality 2D animated data visualizations (counters, exponential curves, progress bars)
directly to MP4 or PNG sequence using Pillow and FFmpeg without heavy GUI dependencies.
"""
import argparse
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# --- UNIVERSAL HINDI / DEVANAGARI FONT RESOLVER ---
import os
from PIL import ImageFont

def get_hud_font(size=36, text=""):
    is_hindi = any('\u0900' <= ch <= '\u097f' for ch in str(text or ""))
    candidates = []
    if is_hindi:
        candidates = [
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Khand-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/NotoSansDevanagari-VF.ttf",
            "/data/user/0/com.termux/files/home/.gemini/config/skills/viral-thumbnail-master/scripts/fonts/mukta_Mukta-ExtraBold.ttf"
        ]
    else:
        candidates = [
            "/data/user/0/com.termux/files/home/.fonts/english/Anton-Regular.ttf",
            "/data/user/0/com.termux/files/home/.fonts/english/LiberationSans-Bold.ttf",
            "/data/user/0/com.termux/files/home/.fonts/hindi/Baloo2-ExtraBold.ttf"
        ]
    for c in candidates:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                pass
    return ImageFont.load_default()

FONTS_DIR = Path("/data/user/0/com.termux/files/home/.gemini/config/skills/viral-thumbnail-master/scripts/fonts")


def load_best_font(size: int):
    candidates = [
        FONTS_DIR / "anton_Anton-Regular.ttf",
        FONTS_DIR / "mukta_Mukta-ExtraBold.ttf",
        FONTS_DIR / "poppins_Poppins-Bold.ttf"
    ]
    for c in candidates:
        if c.exists():
            return ImageFont.truetype(str(c), size)
    return ImageFont.load_default()


def render_counter_animation(
    start_val: int,
    end_val: int,
    prefix: str,
    suffix: str,
    out_mp4: Path,
    duration_sec: float = 3.0,
    fps: int = 30,
    w: int = 1080,
    h: int = 600,
    label: str = ""
):
    total_frames = int(duration_sec * fps)
    tmp_dir = Path(tempfile.mkdtemp(prefix="dataviz_counter_"))

    font_num = load_best_font(120)
    font_label = load_best_font(42)

    try:
        for f in range(total_frames):
            # Smooth cubic ease-out
            t = f / float(max(1, total_frames - 1))
            ease_t = 1.0 - math.pow(1.0 - t, 3)
            current_val = int(start_val + (end_val - start_val) * ease_t)

            # Dark transparent / charcoal canvas
            img = Image.new("RGBA", (w, h), (18, 22, 25, 235))
            draw = ImageDraw.Draw(img)

            # Draw outer rounded border with electric gold accent
            draw.rounded_rectangle([20, 20, w - 20, h - 20], radius=32, outline=(255, 210, 63, 180), width=4)

            # Label text
            if label:
                draw.text((w // 2, 90), label.upper(), font=font_label, fill=(180, 195, 205), anchor="mm")

            # Counter text
            val_str = f"{prefix}{current_val:,}{suffix}"
            # Shadow
            draw.text((w // 2 + 3, h // 2 + 25 + 3), val_str, font=font_num, fill=(0, 0, 0, 160), anchor="mm")
            # Hero text
            draw.text((w // 2, h // 2 + 25), val_str, font=font_num, fill=(255, 210, 63), anchor="mm")

            # Small progress underline
            bar_w = int((w - 160) * ease_t)
            draw.rounded_rectangle([80, h - 90, 80 + bar_w, h - 78], radius=6, fill=(255, 80, 0))

            frame_path = tmp_dir / f"frame_{f:04d}.png"
            img.save(frame_path)

        # Assemble with FFmpeg
        out_mp4.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "ffmpeg", "-y",
            "-framerate", str(fps),
            "-i", str(tmp_dir / "frame_%04d.png"),
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-preset", "veryfast",
            "-crf", "18",
            str(out_mp4)
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode != 0:
            print(f"FFmpeg error: {res.stderr[-300:]}", file=sys.stderr)
            return False
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    return True


def render_curve_animation(
    out_mp4: Path,
    title: str = "THE 1% COMPOUNDING RULE",
    duration_sec: float = 3.5,
    fps: int = 30,
    w: int = 1280,
    h: int = 720
):
    total_frames = int(duration_sec * fps)
    tmp_dir = Path(tempfile.mkdtemp(prefix="dataviz_curve_"))

    font_title = load_best_font(46)
    font_badge = load_best_font(60)

    try:
        # Precompute points for exponential curve: y = e^(k*x)
        margin_x, margin_y = 140, 120
        plot_w = w - (margin_x * 2)
        plot_h = h - (margin_y * 2)

        curve_pts = []
        num_pts = 200
        for i in range(num_pts):
            norm_x = i / float(num_pts - 1)
            # Exponential compounding formula (1.01)^365 = 37.78
            norm_y = (math.exp(3.63 * norm_x) - 1.0) / (math.exp(3.63) - 1.0)
            px = margin_x + int(norm_x * plot_w)
            py = (h - margin_y) - int(norm_y * plot_h)
            curve_pts.append((px, py))

        for f in range(total_frames):
            t = f / float(max(1, total_frames - 1))
            ease_t = 1.0 - math.pow(1.0 - t, 2.5)
            active_count = max(2, int(ease_t * len(curve_pts)))

            img = Image.new("RGBA", (w, h), (14, 18, 22, 240))
            draw = ImageDraw.Draw(img)

            # Draw subtle grid lines
            for gy in range(h - margin_y, margin_y - 20, -80):
                draw.line([(margin_x, gy), (w - margin_x, gy)], fill=(40, 50, 60, 120), width=1)
            for gx in range(margin_x, w - margin_x + 20, 120):
                draw.line([(gx, margin_y), (gx, h - margin_y)], fill=(40, 50, 60, 120), width=1)

            # Axes
            draw.line([(margin_x, margin_y), (margin_x, h - margin_y)], fill=(150, 165, 180), width=3)
            draw.line([(margin_x, h - margin_y), (w - margin_x, h - margin_y)], fill=(150, 165, 180), width=3)

            # Title
            draw.text((margin_x + 10, 50), title.upper(), font=font_title, fill=(255, 255, 255))

            # Draw progressive curve
            visible_pts = curve_pts[:active_count]
            draw.line(visible_pts, fill=(0, 230, 160), width=8)

            # Glow leading head dot
            tip_x, tip_y = visible_pts[-1]
            draw.ellipse([tip_x - 14, tip_y - 14, tip_x + 14, tip_y + 14], fill=(0, 255, 180, 120))
            draw.ellipse([tip_x - 8, tip_y - 8, tip_x + 8, tip_y + 8], fill=(255, 255, 255))

            # Big payoff badge near the peak
            if ease_t > 0.65:
                badge_str = "37.8x BETTER"
                draw.text((tip_x - 40, tip_y - 50), badge_str, font=font_badge, fill=(255, 210, 63), anchor="rb")

            frame_path = tmp_dir / f"frame_{f:04d}.png"
            img.save(frame_path)

        # Assemble MP4
        out_mp4.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "ffmpeg", "-y",
            "-framerate", str(fps),
            "-i", str(tmp_dir / "frame_%04d.png"),
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-preset", "veryfast",
            "-crf", "18",
            str(out_mp4)
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode != 0:
            print(f"FFmpeg error: {res.stderr[-300:]}", file=sys.stderr)
            return False
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    return True


def main():
    parser = argparse.ArgumentParser(description="Kinetic Data-Viz Artist")
    parser.add_argument("--type", choices=["counter", "curve"], default="curve", help="Animation type")
    parser.add_argument("--start", type=int, default=0, help="Counter start value")
    parser.add_argument("--end", type=int, default=500000, help="Counter end value")
    parser.add_argument("--prefix", default="₹", help="Counter prefix")
    parser.add_argument("--suffix", default="", help="Counter suffix")
    parser.add_argument("--label", default="TOTAL LOSS DETECTED", help="Counter header label")
    parser.add_argument("--title", default="THE 1% COMPOUNDING RULE", help="Curve chart title")
    parser.add_argument("--output", type=Path, default=Path("chart_animation.mp4"), help="Target MP4 path")
    parser.add_argument("--duration", type=float, default=3.0, help="Duration in seconds")
    args = parser.parse_args()

    print("=" * 65)
    print("📊 KINETIC DATA-VIZ ARTIST: ANIMATING PROCEDURAL GRAPHICS")
    print("=" * 65)
    print(f"Type: {args.type} | Duration: {args.duration}s | Target: {args.output}")

    if args.type == "counter":
        ok = render_counter_animation(
            start_val=args.start,
            end_val=args.end,
            prefix=args.prefix,
            suffix=args.suffix,
            out_mp4=args.output,
            duration_sec=args.duration,
            label=args.label
        )
    else:
        ok = render_curve_animation(
            out_mp4=args.output,
            title=args.title,
            duration_sec=args.duration
        )

    if ok:
        print("\n✅ Animation Rendered Successfully!")
        print(f"File: {args.output}")
        print("Ready to composite over video timeline or use standalone.")
    else:
        print("\n❌ Rendering failed.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
