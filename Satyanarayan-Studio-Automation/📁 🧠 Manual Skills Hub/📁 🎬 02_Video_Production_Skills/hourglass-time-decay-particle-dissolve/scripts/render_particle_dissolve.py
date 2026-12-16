#!/usr/bin/env python3
import subprocess, argparse, random
from PIL import Image, ImageDraw

def render_dissolve(output_mp4, duration=2.0, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    particles = [(random.randint(400, 1500), random.randint(300, 800), random.randint(2, 6)) for _ in range(350)]
    
    for i in range(total_frames):
        t = i / total_frames
        img = Image.new("RGB", (w, h), (14, 16, 22))
        d = ImageDraw.Draw(img)
        
        # Center document disappearing
        doc_alpha = int((1 - t) * 220)
        if doc_alpha > 0:
            d.rectangle([(600, 300), (1320, 780)], outline=(180, 150, 100), width=3)
            d.text((960, 540), "TIME DECAY", fill=(180, 150, 100), anchor="mm")
            
        # Particles blowing away to the right
        for px, py, psize in particles:
            cur_x = int(px + t * 400 + random.randint(-5, 5))
            cur_y = int(py - t * 150 + random.randint(-5, 5))
            d.ellipse([(cur_x, cur_y), (cur_x + psize, cur_y + psize)], fill=(220, 180, 110))
            
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render particle dissolve.")
    parser.add_argument("--output", "-o", type=str, default="dissolve.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    render_dissolve(args.output, args.duration)
