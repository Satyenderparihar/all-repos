#!/usr/bin/env python3
"""Forensic Evidence Animator - Classified Document & Redaction Visuals Engine.
Renders high-retention investigative overlays: sliding black redacted censor bars,
yellow highlighter wipes, and distressed rubber stamps directly to 1080p MP4 using Pillow and FFmpeg.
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

FONTS_DIR = Path("/data/user/0/com.termux/files/home/.gemini/config/skills/viral-thumbnail-master/scripts/fonts")


def load_font(size: int, bold: bool = True):
    candidates = [
        FONTS_DIR / "anton_Anton-Regular.ttf",
        FONTS_DIR / "poppins_Poppins-Bold.ttf",
        FONTS_DIR / "mukta_Mukta-ExtraBold.ttf"
    ]
    for c in candidates:
        if c.exists():
            return ImageFont.truetype(str(c), size)
    return ImageFont.load_default()


def render_redaction_reveal(
    secret_text: str,
    out_mp4: Path,
    duration_sec: float = 2.5,
    fps: int = 30,
    w: int = 1280,
    h: int = 400
):
    total_frames = int(duration_sec * fps)
    tmp_dir = Path(tempfile.mkdtemp(prefix="forensic_redact_"))

    font = load_font(64)
    doc_bg_color = (242, 238, 228)  # Tactile vintage paper
    text_color = (25, 25, 28)

    try:
        # Measure text
        dummy_img = Image.new("RGB", (w, h), doc_bg_color)
        d = ImageDraw.Draw(dummy_img)
        bbox = d.textbbox((w // 2, h // 2), secret_text, font=font, anchor="mm")
        tx0, ty0, tx1, ty1 = bbox
        pad = 20
        box_x0 = tx0 - pad
        box_y0 = ty0 - 10
        box_x1 = tx1 + pad
        box_y1 = ty1 + 10
        box_w = box_x1 - box_x0

        for f in range(total_frames):
            t = f / float(max(1, total_frames - 1))
            # First 30% stay fully redacted, next 45% slide away, last 25% hold
            if t < 0.25:
                reveal_pct = 0.0
            elif t > 0.75:
                reveal_pct = 1.0
            else:
                reveal_pct = (t - 0.25) / 0.50
                reveal_pct = 1.0 - math.pow(1.0 - reveal_pct, 3)

            img = Image.new("RGB", (w, h), doc_bg_color)
            draw = ImageDraw.Draw(img)

            # Draw paper noise/lines
            for line_y in range(50, h, 60):
                draw.line([(60, line_y), (w - 60, line_y)], fill=(225, 220, 208), width=1)

            # Draw secret text
            draw.text((w // 2, h // 2), secret_text, font=font, fill=text_color, anchor="mm")

            # Draw black redacted censor bar sliding from left to right or wiping off
            remaining_w = int(box_w * (1.0 - reveal_pct))
            if remaining_w > 0:
                bar_x1 = box_x1
                bar_x0 = box_x1 - remaining_w
                draw.rectangle([bar_x0, box_y0, bar_x1, box_y1], fill=(12, 12, 14))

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


def render_rubber_stamp(
    stamp_text: str,
    out_mp4: Path,
    stamp_color: str = "red",
    duration_sec: float = 2.0,
    fps: int = 30,
    w: int = 1280,
    h: int = 720
):
    total_frames = int(duration_sec * fps)
    tmp_dir = Path(tempfile.mkdtemp(prefix="forensic_stamp_"))

    font = load_font(100)
    ink_color = (210, 35, 40) if stamp_color == "red" else (20, 20, 25)

    try:
        # Pre-render stamp image
        stamp_img = Image.new("RGBA", (800, 300), (0, 0, 0, 0))
        d_stamp = ImageDraw.Draw(stamp_img)
        # Double bordered distressed rectangle
        d_stamp.rounded_rectangle([10, 10, 790, 290], radius=16, outline=ink_color, width=10)
        d_stamp.rounded_rectangle([25, 25, 775, 275], radius=10, outline=ink_color, width=4)
        d_stamp.text((400, 150), stamp_text.upper(), font=font, fill=ink_color, anchor="mm")
        # Rotate slightly by -7 degrees
        stamp_rot = stamp_img.rotate(-7, resample=Image.Resampling.BILINEAR, expand=True)

        hit_frame = int(0.4 * fps)  # Stamp lands at 0.4s

        for f in range(total_frames):
            img = Image.new("RGBA", (w, h), (18, 22, 25, 220))

            if f >= hit_frame:
                progress = (f - hit_frame) / float(fps * 0.15)
                if progress < 1.0:
                    # Overshoot settle bounce: 1.35 -> 0.98 -> 1.0
                    scale = 1.0 + 0.35 * (1.0 - progress)
                else:
                    scale = 1.0

                sw = int(stamp_rot.width * scale)
                sh = int(stamp_rot.height * scale)
                scaled_stamp = stamp_rot.resize((max(1, sw), max(1, sh)), Image.Resampling.BILINEAR)

                px = (w - sw) // 2
                py = (h - sh) // 2
                img.paste(scaled_stamp, (px, py), scaled_stamp)

            frame_path = tmp_dir / f"frame_{f:04d}.png"
            img.convert("RGB").save(frame_path)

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
    parser = argparse.ArgumentParser(description="Forensic Evidence Animator")
    parser.add_argument("--mode", choices=["redact", "stamp"], default="redact", help="Animation mode")
    parser.add_argument("--text", default="CLASSIFIED EVIDENCE EXPOSED", help="Text to reveal or stamp")
    parser.add_argument("--color", choices=["red", "black"], default="red", help="Stamp color")
    parser.add_argument("--duration", type=float, default=2.5, help="Duration in seconds")
    parser.add_argument("--output", type=Path, default=Path("forensic_animation.mp4"), help="Output MP4 path")
    args = parser.parse_args()

    print("=" * 65)
    print("🕵️ FORENSIC EVIDENCE ANIMATOR: GENERATING INVESTIGATIVE VISUALS")
    print("=" * 65)
    print(f"Mode: {args.mode} | Text: \"{args.text}\" | Target: {args.output}")

    if args.mode == "redact":
        ok = render_redaction_reveal(args.text, args.output, duration_sec=args.duration)
    else:
        ok = render_rubber_stamp(args.text, args.output, stamp_color=args.color, duration_sec=args.duration)

    if ok:
        print("\n✅ Forensic Visual Animation Rendered Successfully!")
        print(f"File: {args.output}")
    else:
        print("\n❌ Render failed.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
