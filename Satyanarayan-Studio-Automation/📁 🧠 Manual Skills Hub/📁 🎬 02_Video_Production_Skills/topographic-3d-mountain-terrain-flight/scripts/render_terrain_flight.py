#!/usr/bin/env python3
import subprocess, argparse, math
from PIL import Image, ImageDraw

def render_terrain(output_mp4, duration=2.5, fps=30):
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
        img = Image.new("RGB", (w, h), (18, 22, 28))
        d = ImageDraw.Draw(img)
        
        # 3D Perspective Contour lines
        offset_y = int(t * 180)
        for row in range(12):
            y_base = 400 + row * 55 + (offset_y % 55)
            pts = []
            for col in range(25):
                x = col * 80
                # wave mountain heights
                elevation = int(math.sin(col * 0.4 + row * 0.6) * 65)
                pts.append((x, y_base - elevation))
            d.line(pts, fill=(80 + row * 10, 140 + row * 8, 200), width=2)
            
        d.text((w//2, 100), "HIMALAYAN BORDER ZONE // 3D TOPOGRAPHIC FLIGHT", fill=(200, 230, 255), anchor="mm")
        proc.stdin.write(img.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"Rendered: {output_mp4}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render topographic flight.")
    parser.add_argument("--output", "-o", type=str, default="terrain_flight.mp4")
    parser.add_argument("--duration", "-d", type=float, default=2.5)
    args = parser.parse_args()
    render_terrain(args.output, args.duration)
