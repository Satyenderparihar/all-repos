#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
from PIL import Image, ImageDraw

def render_pause(output_mp4, duration=2.5):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (14, 15, 18))
        draw = ImageDraw.Draw(img)
        draw.text((w // 2 - 240, 280), "STOP. CHOOSE OPTION A OR B", fill=(255, 220, 0))
        draw.rounded_rectangle([300, 420, 850, 680], radius=16, fill=(24, 28, 36), outline=(0, 220, 255), width=4)
        draw.text((450, 520), "OPTION A", fill=(255, 255, 255))
        draw.rounded_rectangle([1070, 420, 1620, 680], radius=16, fill=(24, 28, 36), outline=(255, 60, 60), width=4)
        draw.text((1220, 520), "OPTION B", fill=(255, 255, 255))
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    print(f"✅ Veritasium Thought Experiment Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    render_pause(args.output)
