#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
from PIL import Image, ImageDraw

def render_clock(output_mp4, duration=2.0):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    dates = ["1971", "1991", "2008", "2026"]
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (15, 15, 18))
        draw = ImageDraw.Draw(img)
        cur_date = dates[int((f / total_frames) * len(dates)) % len(dates)]
        
        # Split flap box
        draw.rounded_rectangle([w // 2 - 240, h // 2 - 140, w // 2 + 240, h // 2 + 140], radius=16, fill=(24, 25, 30), outline=(255, 200, 50), width=4)
        draw.line([(w // 2 - 240, h // 2), (w // 2 + 240, h // 2)], fill=(10, 10, 10), width=6)
        draw.text((w // 2 - 80, h // 2 - 30), cur_date, fill=(255, 255, 255))
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    print(f"✅ Split-Flap Clock Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    render_clock(args.output)
