#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
from PIL import Image, ImageDraw

def render_streak(output_mp4, duration=1.5):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    cx, cy = w // 2, h // 2
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (10, 12, 16))
        draw = ImageDraw.Draw(img)
        progress = f / max(total_frames - 1, 1)
        flare_w = int(w * math.sin(progress * math.pi))
        
        # Horizontal Anamorphic Cyan Flare Line
        draw.line([(cx - flare_w // 2, cy), (cx + flare_w // 2, cy)], fill=(0, 200, 255), width=8)
        draw.line([(cx - flare_w // 2, cy), (cx + flare_w // 2, cy)], fill=(255, 255, 255), width=2)
        draw.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(220, 240, 255))
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    print(f"✅ Anamorphic Blue Lens Streak Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    parser.add_argument("--duration", "-d", type=float, default=1.5)
    args = parser.parse_args()
    render_streak(args.output, args.duration)
