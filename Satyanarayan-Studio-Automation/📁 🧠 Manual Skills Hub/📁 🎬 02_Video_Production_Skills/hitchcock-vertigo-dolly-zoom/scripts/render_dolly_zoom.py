#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
from PIL import Image, ImageDraw

def render_dolly_zoom(output_mp4, duration=2.0):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    cx, cy = w // 2, h // 2
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (18, 18, 22))
        draw = ImageDraw.Draw(img)
        progress = f / max(total_frames - 1, 1)
        bg_zoom = 1.0 + 0.8 * progress # Background stretches
        
        # Background perspective grid
        for r in range(100, 1200, 80):
            rad = int(r * bg_zoom)
            draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=(35, 38, 48), width=2)
            
        # Foreground subject stays constant
        draw.rounded_rectangle([cx - 180, cy - 240, cx + 180, cy + 240], radius=16, fill=(255, 220, 0), outline=(255, 255, 255), width=4)
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    print(f"✅ Hitchcock Dolly Zoom Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    render_dolly_zoom(args.output)
