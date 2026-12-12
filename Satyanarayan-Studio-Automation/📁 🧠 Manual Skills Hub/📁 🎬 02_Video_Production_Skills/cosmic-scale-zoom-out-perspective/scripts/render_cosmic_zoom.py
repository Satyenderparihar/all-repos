#!/usr/bin/env python3
import subprocess, argparse
from PIL import Image, ImageDraw

def render_cosmic(output_mp4, duration=2.5, fps=30):
    w, h = 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "ultrafast",
        output_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    
    stages = ["HUMAN CELL (10^-5 m)", "ROOM SCALE (10^0 m)", "CITY SCALE (10^4 m)", "PLANET EARTH (10^7 m)", "SOLAR SYSTEM (10^12 m)", "OBSERVABLE UNIVERSE (10^26 m)"]
    for i in range(total_frames):
        t = i / total_frames
        s_idx = min(len(stages) - 1, int(t * len(stages)))
        
        img = Image.new("RGB", (w, h), (8, 10, 18))
        d = ImageDraw.Draw(img)
        
        # Exponential zoom rings
        r = int(20 + (t**2) * 800)
        d.ellipse([(w//2 - r, h//2 - r), (w//2 + r, h//2 + r)], outline=(100, 160, 255), width=2)
        d.text((w//2, h//2), stages[s_idx], fill=(240, 245, 255), anchor="mm")
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render cosmic zoom.")
    parser.add_argument("--output", "-o", type=str, default="cosmic_zoom.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.5)
    args = parser.parse_args()
    render_cosmic(args.output, args.duration)
