#!/usr/bin/env python3
import subprocess, argparse
from PIL import Image, ImageDraw

def render_dna(output_mp4, duration=2.0, fps=30):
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
        img = Image.new("RGB", (w, h), (10, 15, 25))
        d = ImageDraw.Draw(img)
        
        # Trajectory laser line
        laser_end_x = int(200 + t * 1500)
        laser_end_y = int(800 - t * 450)
        d.line([(200, 800), (laser_end_x, laser_end_y)], fill=(255, 20, 40), width=6)
        d.ellipse([(laser_end_x - 12, laser_end_y - 12), (laser_end_x + 12, laser_end_y + 12)], fill=(255, 255, 255))
        
        # DNA Gel Electrophoresis Bands
        d.rectangle([(1400, 200), (1750, 750)], outline=(0, 200, 255), width=3)
        d.text((1575, 230), "DNA MATCH: 99.98%", fill=(0, 255, 200), anchor="mm")
        
        for band in range(8):
            by = 280 + band * 55
            d.rectangle([(1440, by), (1540, by + 14)], fill=(0, 180, 255))
            if t > 0.5:
                d.rectangle([(1590, by), (1690, by + 14)], fill=(0, 255, 180)) # perfect match
                
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render forensic DNA trajectory.")
    parser.add_argument("--output", "-o", type=str, default="dna_trajectory.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    render_dna(args.output, args.duration)
