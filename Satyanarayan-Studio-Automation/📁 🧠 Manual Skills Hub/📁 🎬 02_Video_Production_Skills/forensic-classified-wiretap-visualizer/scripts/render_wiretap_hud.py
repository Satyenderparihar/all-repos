#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
from PIL import Image, ImageDraw

def render_wiretap(output_mp4, duration=2.0):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (14, 18, 14))
        draw = ImageDraw.Draw(img)
        # Cassette reels
        angle = f * 0.4
        r1_x, r2_x, ry = 700, 1220, 500
        for r_x in [r1_x, r2_x]:
            draw.ellipse([r_x - 90, ry - 90, r_x + 90, ry + 90], outline=(0, 255, 120), width=4)
            for spoke in range(3):
                sp_ang = angle + spoke * (2 * math.pi / 3)
                draw.line([(r_x, ry), (int(r_x + 80*math.cos(sp_ang)), int(ry + 80*math.sin(sp_ang)))], fill=(0, 255, 120), width=3)
        draw.text((w // 2 - 160, 250), "WIRETAP INTERCEPT // LIVE", fill=(0, 255, 120))
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
    print(f"✅ Classified Wiretap HUD Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    render_wiretap(args.output)
