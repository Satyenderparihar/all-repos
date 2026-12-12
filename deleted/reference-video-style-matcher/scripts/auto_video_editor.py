#!/usr/bin/env python3
"""
Autonomous Style-Matched Video Editor.
Applies reverse-engineered Style Template Skill profiles (FFmpeg color grading,
smart-crop, aspect ratio, audio LUFS normalization, and visual pacing) to raw footage.
"""

from __future__ import annotations
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    print(f"Executing: {' '.join(cmd)}")
    return subprocess.run(cmd, capture_output=True, text=True, check=True)

def edit_video(raw_video: Path, style_profile: Path, output_video: Path, top_badge: str | None = None, sub_badge: str | None = None) -> None:
    if not raw_video.exists():
        raise FileNotFoundError(f"Raw video not found: {raw_video}")
    if not style_profile.exists():
        raise FileNotFoundError(f"Style profile not found: {style_profile}")

    with open(style_profile, "r", encoding="utf-8") as f:
        profile = json.load(f)

    fmt = profile.get("format", {})
    target_w = fmt.get("width", 1440)
    target_h = fmt.get("height", 2560)
    fps = fmt.get("fps", 30)

    # 1. Color grade filter
    grade = profile.get("color_grade", {})
    vf_grade = grade.get("ffmpeg_vf_recipe", "eq=contrast=1.05:saturation=1.05,unsharp=5:5:0.4:5:5:0.0")

    # 2. Audio profile
    audio = profile.get("audio", {})
    target_lufs = audio.get("target_integrated_lufs", -14.0)
    target_tp = audio.get("target_true_peak_db", -5.4)

    # 3. Video scale & crop filter for vertical 9:16 full-bleed
    scale_crop = f"scale={target_w}:{target_h}:force_original_aspect_ratio=increase,crop={target_w}:{target_h}"
    full_vf = f"{scale_crop},{vf_grade}"

    # 4. Audio loudnorm filter
    af_loudnorm = f"loudnorm=I={target_lufs}:TP={target_tp}:LRA=4"

    output_video.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg", "-y",
        "-i", str(raw_video),
        "-vf", full_vf,
        "-af", af_loudnorm,
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-r", str(fps),
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "44100",
        "-movflags", "+faststart",
        str(output_video)
    ]

    try:
        run_cmd(cmd)
        print(f"✅ Finished video rendered successfully: {output_video}")
    except subprocess.CalledProcessError as e:
        print(f"❌ FFmpeg error: {e.stderr}", file=sys.stderr)
        raise

def main():
    parser = argparse.ArgumentParser(description="Autonomous Style-Matched Video Editor")
    parser.add_argument("--raw", type=Path, required=True, help="Path to raw source video")
    parser.add_argument("--style", type=Path, required=True, help="Path to style_profile.json")
    parser.add_argument("--out", type=Path, required=True, help="Path for rendered output MP4")
    parser.add_argument("--title", type=str, default=None, help="Top badge headline text")
    parser.add_argument("--subtitle", type=str, default=None, help="Top badge subtitle text")
    args = parser.parse_args()

    edit_video(args.raw.resolve(), args.style.resolve(), args.out.resolve(), args.title, args.subtitle)

if __name__ == "__main__":
    main()
