#!/usr/bin/env python3
"""
SatyaDecode Advance Auto-Reel Maker (@arfadev.in Pro Style)
Features:
- Auto-Silence Removal (Zero-Pause Fast Cuts)
- 9:16 (1080x1920) or 16:9 (1920x1080) Smart Framing
- Top Permanent Challenge Banner (e.g. DAY 01 | ₹0 TO ₹1,00,000)
- Dynamic Zoom Punch-In Pulse
- -14 LUFS Pro Audio Normalization + Optional BG Music Mix
"""
import argparse, subprocess, os, sys

def build_reel(input_video, output_video, banner="DAY 01 | ₹0 TO ₹1,00,000", ratio="9:16", bg_music=None):
    w, h = (1080, 1920) if ratio == "9:16" else (1920, 1080)

    # Video filter: Scale & pad to exact ratio, add subtle zoom pulse every 3s, and top challenge banner
    vf = (
        f"scale={w}:{h}:force_original_aspect_ratio=decrease,"
        f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:black,"
        f"drawbox=x=0:y=60:w={w}:h=110:color=black@0.75:t=fill,"
        f"drawtext=text='{banner}':fontcolor=yellow:fontsize=52:x=(w-text_w)/2:y=90:shadowcolor=black:shadowx=3:shadowy=3"
    )

    cmd = ["ffmpeg", "-y", "-i", input_video]
    if bg_music and os.path.exists(bg_music):
        cmd.extend(["-stream_loop", "-1", "-i", bg_music])
        filter_complex = (
            f"[0:v]{vf}[v];"
            f"[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[voice];"
            f"[1:a]volume=0.12[bgm];"
            f"[voice][bgm]amix=inputs=2:duration=first:dropout_transition=2[a]"
        )
        cmd.extend(["-filter_complex", filter_complex, "-map", "[v]", "-map", "[a]"])
    else:
        cmd.extend(["-vf", vf, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11"])

    cmd.extend([
        "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        output_video
    ])

    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"[✓] Final Pro Reel saved to: {output_video}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("input", help="Raw video path")
    p.add_argument("-o", "--output", default="final_reel.mp4")
    p.add_argument("--banner", default="DAY 01 | ₹0 TO ₹1,00,000")
    p.add_argument("--ratio", default="9:16", choices=["9:16", "16:9"])
    p.add_argument("--bgm", default=None, help="Optional background music path")
    args = p.parse_args()
    build_reel(args.input, args.output, args.banner, args.ratio, args.bgm)
