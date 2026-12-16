#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
from PIL import Image, ImageDraw

def render_pinboard(output_mp4, duration=2.0):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (35, 26, 18)) # Cork background
        draw = ImageDraw.Draw(img)
        progress = f / max(total_frames - 1, 1)
        shift = int(60 * math.sin(progress * math.pi))
        
        # Pinned photos
        draw.rectangle([300 + shift, 200, 650 + shift, 600], fill=(240, 240, 235), outline=(0, 0, 0), width=4)
        draw.rectangle([1100 - shift, 240, 1450 - shift, 640], fill=(240, 240, 235), outline=(0, 0, 0), width=4)
        # Red string
        draw.line([(475 + shift, 400), (1275 - shift, 440)], fill=(220, 20, 20), width=5)
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    print(f"✅ 3D Detective Pinboard Orbit Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    render_pinboard(args.output)
