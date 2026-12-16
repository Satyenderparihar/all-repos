#!/usr/bin/env python3
import os, sys, math, subprocess, argparse
from PIL import Image, ImageDraw

def render_satellite_zoom(output_mp4, duration=2.5, target="RESERVE BANK VAULT"):
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    fps, w, h = 24, 1920, 1080
    total_frames = int(duration * fps)
    
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}",
           "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", output_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    for f in range(total_frames):
        img = Image.new("RGB", (w, h), (12, 14, 18))
        draw = ImageDraw.Draw(img)
        progress = f / max(total_frames - 1, 1)
        alt_km = max(0.2, 450.0 * (1.0 - progress)**2.2)
        
        # Grid lines
        for gx in range(0, w, 120):
            draw.line([(gx, 0), (gx, h)], fill=(25, 30, 40))
        for gy in range(0, h, 120):
            draw.line([(0, gy), (w, gy)], fill=(25, 30, 40))
            
        # Target reticle
        cx, cy = w // 2, h // 2
        r = int(60 + 20 * math.sin(f * 0.4))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 60, 60), width=3)
        draw.line([(cx - r - 20, cy), (cx + r + 20, cy)], fill=(255, 60, 60), width=2)
        draw.line([(cx, cy - r - 20), (cx, cy + r + 20)], fill=(255, 60, 60), width=2)
        
        # Altitude HUD
        draw.rounded_rectangle([60, 60, 420, 160], radius=12, fill=(18, 20, 26), outline=(0, 220, 255), width=2)
        draw.text((80, 80), f"ALTITUDE: {alt_km:.1f} KM", fill=(0, 220, 255))
        draw.text((80, 115), f"TARGET: {target}", fill=(255, 255, 255))
        
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✅ Satellite Zoom Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", required=True)
    parser.add_argument("--duration", "-d", type=float, default=2.0)
    args = parser.parse_args()
    render_satellite_zoom(args.output, args.duration)
