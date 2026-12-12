#!/usr/bin/env python3
"""Micro-Teaser Trailer Cutter - 15-Second Pre-Launch Hype Engine.
Cuts hyper-fast 10-15s teaser trailers from master videos with blurred-wing vertical framing
for WhatsApp Status, Instagram Stories, and Telegram pre-launch hype.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path


def cut_micro_teaser(
    master_mp4: Path,
    out_teaser: Path,
    start_sec: float = 0.0,
    duration_sec: float = 12.0
) -> bool:
    if not master_mp4.exists():
        print(f"Error: Master video not found: {master_mp4}", file=sys.stderr)
        return False

    out_teaser.parent.mkdir(parents=True, exist_ok=True)

    # 9:16 vertical format (1080x1920) for Stories/Status with rapid tempo
    target_w, target_h = 1080, 1920
    filter_complex = (
        f"[0:v]scale={target_w}:{target_h}:force_original_aspect_ratio=increase,"
        f"crop={target_w}:{target_h},boxblur=25:5[bg];"
        f"[0:v]scale={target_w}:-1[fg];"
        f"[bg][fg]overlay=(W-w)/2:(H-h)/2[v]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-ss", str(start_sec),
        "-t", str(duration_sec),
        "-i", str(master_mp4),
        "-filter_complex", filter_complex,
        "-map", "[v]",
        "-map", "0:a?",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "22",
        "-c:a", "aac",
        "-b:a", "192k",
        str(out_teaser)
    ]

    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        print(f"FFmpeg error: {res.stderr[-300:]}", file=sys.stderr)
        return False

    return True


def main():
    parser = argparse.ArgumentParser(description="Micro-Teaser Trailer Cutter")
    parser.add_argument("input", type=Path, help="Input master 16:9 video path")
    parser.add_argument("output", type=Path, help="Target 9:16 teaser MP4 path")
    parser.add_argument("--start", type=float, default=0.0, help="Start time in seconds")
    parser.add_argument("--duration", type=float, default=12.0, help="Teaser duration (default 12s)")
    args = parser.parse_args()

    print("=" * 65)
    print("⚡ MICRO-TEASER TRAILER CUTTER: PRE-LAUNCH HYPE ENGINE")
    print("=" * 65)
    print(f"Input: {args.input}")
    print(f"Output: {args.output}")
    print(f"Duration: {args.duration}s (Perfect for WhatsApp Status & Stories)")
    print("=" * 65)

    ok = cut_micro_teaser(args.input, args.output, args.start, args.duration)

    if ok:
        print(f"\n✅ Micro-Teaser Cut Successfully!")
        print(f"File: {args.output}")
    else:
        print("\n❌ Failed to cut teaser.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
