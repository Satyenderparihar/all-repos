#!/usr/bin/env python3
import subprocess, argparse
from PIL import Image, ImageDraw

def render_map(output_mp4, duration=2.5, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    for i in range(total_frames):
        t = i / total_frames
        img = Image.new("RGB", (w, h), (18, 24, 35))
        d = ImageDraw.Draw(img)
        
        # Grid lines
        for x in range(0, w, 150):
            d.line([(x, 0), (x, h)], fill=(25, 34, 48), width=1)
        for y in range(0, h, 150):
            d.line([(0, y), (w, y)], fill=(25, 34, 48), width=1)
            
        # Glowing shipping route
        end_x = int(300 + t * 1300)
        end_y = int(600 - t * 200)
        d.line([(300, 600), (end_x, end_y)], fill=(0, 220, 255), width=5)
        d.ellipse([(end_x - 10, end_y - 10), (end_x + 10, end_y + 10)], fill=(255, 240, 0))
        
        # Chokepoint Alert
        d.rectangle([(w//2 - 250, 80), (w//2 + 250, 150)], fill=(40, 15, 20), outline=(255, 40, 50), width=3)
        d.text((w//2, 115), "RED SEA CHOKEPOINT BLOCKED", fill=(255, 200, 200), anchor="mm")
        
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render shipping route map.")
    parser.add_argument("--output", "-o", type=str, default="shipping_map.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.5)
    args = parser.parse_args()
    render_map(args.output, args.duration)
