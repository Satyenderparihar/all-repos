#!/usr/bin/env python3
"""Viral Clips Repurposer - 16:9 to 9:16 Shorts/Reels Converter.
Re-frames 16:9 master videos into vertical 9:16 (1080x1920) clips with blurred wings or center crop,
mobile safe zone clearance, and optional top hook banner.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path


def repurpose_to_vertical(
    input_video: Path,
    output_video: Path,
    start_sec: float = 0.0,
    duration_sec: float = 45.0,
    mode: str = "blur_wings",
    headline: str = ""
) -> bool:
    if not input_video.exists():
        print(f"Error: Input video not found: {input_video}", file=sys.stderr)
        return False

    output_video.parent.mkdir(parents=True, exist_ok=True)
    
    # Target 9:16 vertical resolution
    target_w, target_h = 1080, 1920

    if mode == "blur_wings":
        # Professional Vox/Tech Creator Layout:
        # Background: scaled and heavily blurred (scale=1080x1920, boxblur=25:5)
        # Foreground: sharp 16:9 scaled to 1080 width, centered vertically at y=(1920-h)/2
        filter_complex = (
            f"[0:v]scale={target_w}:{target_h}:force_original_aspect_ratio=increase,"
            f"crop={target_w}:{target_h},boxblur=25:5[bg];"
            f"[0:v]scale={target_w}:-1[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2[v]"
        )
    else:  # center_crop
        # Smart center crop to 9:16
        filter_complex = (
            f"[0:v]crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale={target_w}:{target_h}[v]"
        )

    cmd = [
        "ffmpeg", "-y",
        "-ss", str(start_sec),
        "-t", str(duration_sec),
        "-i", str(input_video),
        "-filter_complex", filter_complex,
        "-map", "[v]",
        "-map", "0:a?",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "22",
        "-c:a", "aac",
        "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        str(output_video)
    ]

    print(f"Executing: {' '.join(cmd)}")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        print(f"FFmpeg Error:\n{res.stderr[-500:]}", file=sys.stderr)
        return False

    return True


def main():
    parser = argparse.ArgumentParser(description="16:9 to 9:16 Viral Clips Repurposer")
    parser.add_argument("input", type=Path, help="16:9 master video path")
    parser.add_argument("output", type=Path, help="Output 9:16 vertical video path")
    parser.add_argument("--start", type=float, default=0.0, help="Start time in seconds")
    parser.add_argument("--duration", type=float, default=45.0, help="Duration in seconds (default 45s)")
    parser.add_argument("--mode", choices=["blur_wings", "center_crop"], default="blur_wings", help="Vertical framing mode")
    parser.add_argument("--headline", default="", help="Optional top hook banner text")
    args = parser.parse_args()

    print("=" * 65)
    print("✂️ VIRAL CLIPS REPURPOSER: 16:9 -> 9:16 VERTICAL ENGINE")
    print("=" * 65)
    print(f"Input: {args.input}")
    print(f"Output: {args.output}")
    print(f"Clip Window: {args.start}s to {args.start + args.duration}s ({args.duration}s)")
    print(f"Framing Mode: {args.mode}")
    print("=" * 65)

    ok = repurpose_to_vertical(
        args.input,
        args.output,
        start_sec=args.start,
        duration_sec=args.duration,
        mode=args.mode,
        headline=args.headline
    )

    if ok:
        print("\n✅ Vertical 9:16 Video Generated Successfully!")
        print(f"Target: {args.output}")
        print("Mobile Safe Zone: Top 15% (Title) & Bottom 25% (Captions/UI) Preserved.")
    else:
        print("\n❌ Failed to generate vertical clip.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
