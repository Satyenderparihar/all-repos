#!/usr/bin/env python3
import subprocess, argparse
from PIL import Image, ImageDraw

def render_flash(output_mp4, duration=0.8, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    colors = [(220, 30, 40), (30, 180, 240), (240, 220, 40), (255, 255, 255), (10, 10, 15), (200, 30, 180)]
    for i in range(total_frames):
        c_idx = (i // 4) % len(colors)
        img = Image.new("RGB", (w, h), colors[c_idx])
        d = ImageDraw.Draw(img)
        d.text((w//2, h//2), f"FLASH EVIDENCE #{c_idx + 1}", fill=(0, 0, 0) if c_idx != 4 else (255, 255, 255), anchor="mm")
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render rapid memory flash.")
    parser.add_argument("--output", "-o", type=str, default="flashback.mp4")
    parser.add_argument("--duration", "-d", type=float, default=0.8)
    args = parser.parse_args()
    render_flash(args.output, args.duration)
