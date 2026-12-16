#!/usr/bin/env python3
"""
scripts/render_3d_camera.py — Magnates Media & Lemmino 2.5D Isometric 3D Camera Engine
Part of Satyanarayan Studio: magnates-3d-documentary-camera

Renders cinematic 2.5D perspective camera moves (fly-throughs, orbits, tilt-shift drift)
over evidence cards, documents, and currency notes using Pillow, NumPy, and FFmpeg.
"""

import os
import sys
import math
import subprocess
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

WIDTH = 1920
HEIGHT = 1080
FPS = 24

def find_perspective_coeffs(source_coords, target_coords):
    """
    Computes 8-coefficient projective transformation matrix
    for PIL Image.transform(PERSPECTIVE).
    """
    matrix = []
    for (sx, sy), (dx, dy) in zip(source_coords, target_coords):
        matrix.append([dx, dy, 1, 0, 0, 0, -sx * dx, -sx * dy])
        matrix.append([0, 0, 0, dx, dy, 1, -sy * dx, -sy * dy])
    A = np.array(matrix, dtype=np.float64)
    B = np.array(source_coords, dtype=np.float64).reshape(8)
    res = np.linalg.solve(A, B)
    return res

def create_tabletop_background(w, h):
    """Creates a dark charcoal textured tabletop background with a subtle warm vignette."""
    bg = Image.new("RGB", (w, h), (18, 18, 20))
    draw = ImageDraw.Draw(bg)
    
    # Warm radial vignette in center
    cx, cy = w // 2, h // 2
    max_radius = int(math.hypot(cx, cy))
    
    # Fast concentric gradients
    for r in range(max_radius, 0, -25):
        t = 1.0 - (r / max_radius)
        # Warm golden amber glow at center, falling off to dark charcoal
        intensity = t ** 1.8
        cr = int(18 + 35 * intensity)
        cg = int(18 + 24 * intensity)
        cb = int(20 + 12 * intensity)
        draw.ellipse([cx - r, cy - int(r * 0.7), cx + r, cy + int(r * 0.7)], fill=(cr, cg, cb))
        
    return bg.filter(ImageFilter.GaussianBlur(radius=30))

def apply_tilt_shift_blur(img, focal_y, focal_band=220):
    """Applies depth-of-field tilt-shift lens blur above and below the focal band."""
    blurred = img.filter(ImageFilter.GaussianBlur(radius=10))
    w, h = img.size
    
    # Alpha mask: 0 (sharp) at focal plane, 255 (blurred) at top and bottom
    mask = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(mask)
    
    for y in range(h):
        dist = abs(y - focal_y)
        if dist > focal_band:
            alpha = int(min(255, ((dist - focal_band) / 200.0) * 255))
            draw.line([(0, y), (w, y)], fill=alpha)
            
    return Image.composite(blurred, img, mask)

def render_3d_sequence(image_path, output_mp4, duration=3.0, camera_move="orbit"):
    """
    Renders 1080p MP4 camera move over the 2.5D perspective card.
    """
    if not os.path.exists(image_path):
        print(f"Error: Image {image_path} not found.", file=sys.stderr)
        return False
        
    total_frames = int(duration * FPS)
    card_img = Image.open(image_path).convert("RGBA")
    
    # Add crisp die-cut white border
    card_img = ImageOps.expand(card_img, border=12, fill=(255, 255, 255, 245))
    cw, ch = card_img.size
    
    # Scale card to fit nicely in 3D frame
    target_card_w = 780
    target_card_h = int(ch * (target_card_w / cw))
    card_img = card_img.resize((target_card_w, target_card_h), Image.Resampling.LANCZOS)
    cw, ch = card_img.size
    
    src_corners = [(0, 0), (cw, 0), (cw, ch), (0, ch)]
    
    bg_base = create_tabletop_background(WIDTH, HEIGHT)
    
    # FFmpeg Pipe
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        output_mp4
    ]
    
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    
    print(f"[3D-Camera] Rendering {total_frames} frames ({duration}s) of '{camera_move}' to {output_mp4}...")
    
    for f in range(total_frames):
        progress = f / max(total_frames - 1, 1)
        # Smooth ease-in-out
        ease = 0.5 - 0.5 * math.cos(math.pi * progress)
        
        # Camera trajectory
        if camera_move == "orbit":
            # Pitch down 22 deg, yawing from -12 deg to +12 deg, gentle push-in
            yaw = math.radians(-14.0 + 28.0 * ease)
            pitch = math.radians(24.0)
            zoom = 1.0 + 0.12 * ease
            pan_x = int(-40 + 80 * ease)
            pan_y = int(20 - 40 * ease)
        elif camera_move == "flythrough":
            # Direct push-in down into the card
            yaw = math.radians(-6.0 + 12.0 * ease)
            pitch = math.radians(28.0 - 8.0 * ease)
            zoom = 0.88 + 0.35 * ease
            pan_x = 0
            pan_y = int(40 - 80 * ease)
        else: # tilt_shift_drift
            yaw = math.radians(-8.0)
            pitch = math.radians(20.0)
            zoom = 1.05 + 0.08 * math.sin(math.pi * ease)
            pan_x = int(-120 + 240 * ease)
            pan_y = 0
            
        # Transform 4 corners based on 3D rotation projection
        cx_target = (WIDTH // 2) + pan_x
        cy_target = (HEIGHT // 2) + pan_y
        
        half_w = (cw * zoom) / 2.0
        half_h = (ch * zoom) / 2.0
        
        # 3D rotation math
        cos_y, sin_y = math.cos(yaw), math.sin(yaw)
        cos_p, sin_p = math.cos(pitch), math.sin(pitch)
        
        def project_pt(x, y):
            # Rotate around Y (yaw)
            x3d = x * cos_y
            z3d = -x * sin_y
            # Rotate around X (pitch)
            y3d = y * cos_p - z3d * sin_p
            z_final = y * sin_p + z3d * cos_p + 1400.0 # Camera distance
            # Perspective divide
            scale = 1400.0 / z_final
            xp = cx_target + x3d * scale
            yp = cy_target + y3d * scale
            return (xp, yp)
            
        p0 = project_pt(-half_w, -half_h)
        p1 = project_pt(half_w, -half_h)
        p2 = project_pt(half_w, half_h)
        p3 = project_pt(-half_w, half_h)
        
        target_corners = [p0, p1, p2, p3]
        
        # Compute perspective coefficients
        try:
            coeffs = find_perspective_coeffs(src_corners, target_corners)
            transformed_card = card_img.transform((WIDTH, HEIGHT), Image.Transform.PERSPECTIVE, coeffs, Image.Resampling.BILINEAR)
        except Exception:
            transformed_card = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
            
        # Create 2-tier soft contact shadow underneath card
        shadow_mask = transformed_card.split()[3]
        shadow_img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
        # Contact shadow (tight)
        shadow_img.paste((10, 8, 12, 170), (0, 16), shadow_mask)
        shadow_blurred = shadow_img.filter(ImageFilter.GaussianBlur(radius=24))
        # Ambient shadow (soft deep)
        shadow_ambient = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
        shadow_ambient.paste((5, 4, 8, 110), (0, 36), shadow_mask)
        shadow_ambient = shadow_ambient.filter(ImageFilter.GaussianBlur(radius=54))
        
        # Composite frame
        frame = bg_base.copy()
        frame.paste(shadow_ambient, (0, 0), shadow_ambient)
        frame.paste(shadow_blurred, (0, 0), shadow_blurred)
        frame.paste(transformed_card, (0, 0), transformed_card)
        
        # Apply tilt-shift depth of field
        frame = apply_tilt_shift_blur(frame, focal_y=cy_target, focal_band=260)
        
        # Push raw RGB frame to FFmpeg
        proc.stdin.write(frame.tobytes())
        
    proc.stdin.close()
    proc.wait()
    print(f"✅ 3D Camera Sequence Rendered: {output_mp4} ({os.path.getsize(output_mp4) / 1024:.1f} KB)")
    return True

def main():
    parser = argparse.ArgumentParser(description="Magnates Media 2.5D Isometric 3D Camera Engine")
    parser.add_argument("--image", "-i", required=True, help="Input card, photo, or document image")
    parser.add_argument("--output", "-o", required=True, help="Path to output MP4 video")
    parser.add_argument("--duration", "-d", type=float, default=3.0, help="Duration in seconds (e.g. 3.0)")
    parser.add_argument("--camera", "-c", choices=["orbit", "flythrough", "tilt_shift_drift"], default="orbit",
                        help="Camera trajectory preset")
    args = parser.parse_args()
    
    render_3d_sequence(args.image, args.output, duration=args.duration, camera_move=args.camera)

if __name__ == "__main__":
    main()
