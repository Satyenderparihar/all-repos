import asyncio
import os
import subprocess
import urllib.request
import urllib.parse
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = "/storage/emulated/0/SatyaDecode_All_In_One_Video_Skills"
WORK_DIR = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/pro_reel"
os.makedirs(WORK_DIR, exist_ok=True)

SCENES = [
    {
        "img": "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/.user_uploaded/media_1796616304329_36994806.jpg",
        "text": "Antigravity अब आपके मोबाइल पर भी आ गया है! मिलिए AntiGem ऐप से।",
        "badge": "BREAKING: MOBILE AI",
        "caption": "ANTIGRAVITY ON MOBILE",
        "mode": "zoom_in",
    },
    {
        "img": "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/.user_uploaded/media_1796616304044_f9ae1531.jpg",
        "text": "एक ही जगह Antigravity, Claude Code, OpenCode और Codex सब कुछ चलता है।",
        "badge": "5+ AI AGENTS",
        "caption": "ALL AGENTS IN ONE APP",
        "mode": "pan_up",
    },
    {
        "img": "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/.user_uploaded/media_1796616303835_3f33c49f.jpg",
        "text": "इसमें 24 एक्टिव MCP सर्वर्स और Auto-Run परमिशन्स का पूरा सपोर्ट मिलता है।",
        "badge": "24 MCP ACTIVE",
        "caption": "FULL AUTO-RUN POWER",
        "mode": "zoom_out",
    },
    {
        "img": "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/.user_uploaded/media_1796616304255_2ea43aef.jpg",
        "text": "GitHub सिंक, Termux सपोर्ट और Jarvis वॉइस के साथ कोडिंग अब फोन से ही करें!",
        "badge": "TRY ANTIGEM NOW",
        "caption": "CODE FROM YOUR PHONE",
        "mode": "scroll_long",
    },
]

def gen_tts():
    import shutil
    prev_dir = "/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/brain/280d4a6a-2065-4f09-b3a8-70a48d0c63dd/scratch/reel_build"
    for i, s in enumerate(SCENES):
        mp3_path = os.path.join(WORK_DIR, f"scene_{i}.mp3")
        prev_mp3 = os.path.join(prev_dir, f"scene_{i}.mp3")
        if os.path.exists(prev_mp3) and os.path.getsize(prev_mp3) > 1000:
            shutil.copyfile(prev_mp3, mp3_path)
            continue
        if os.path.exists(mp3_path) and os.path.getsize(mp3_path) > 1000:
            continue
        q = urllib.parse.quote(s["text"])
        url = f"https://translate.google.com/translate_tts?ie=UTF-8&q={q}&tl=hi&client=tw-ob"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp, open(mp3_path, "wb") as out:
            out.write(resp.read())

def get_duration(path):
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True, check=True
    )
    return float(res.stdout.strip())

def get_font(size):
    for p in [
        "/system/fonts/Roboto-Bold.ttf",
        "/system/fonts/NotoSans-Bold.ttf",
        "/data/user/0/ai.antigem/files/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    ]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def make_overlay(badge, caption, out_png):
    W, H = 1080, 1920
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ov)

    # Top & Bottom dark vignette bars for pro contrast
    for y in range(260):
        alpha = int(220 * (1 - y / 260))
        draw.line([(0, y), (W, y)], fill=(8, 12, 22, alpha))
    for y in range(H - 360, H):
        alpha = int(235 * ((y - (H - 360)) / 360))
        draw.line([(0, y), (W, y)], fill=(8, 12, 22, alpha))

    # Top Badge
    f_badge = get_font(42)
    bbox = draw.textbbox((0, 0), badge, font=f_badge)
    bw, bh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    bx = (W - bw - 64) // 2
    by = 105
    draw.rounded_rectangle([bx, by, bx + bw + 64, by + bh + 34], radius=24, fill=(0, 210, 255, 245))
    draw.text((bx + 32, by + 13), badge, font=f_badge, fill=(10, 14, 24, 255))

    # Bottom Kinetic Caption
    f_cap = get_font(68)
    lb = draw.textbbox((0, 0), caption, font=f_cap)
    lw, lh = lb[2] - lb[0], lb[3] - lb[1]
    lx = (W - lw) // 2
    ly = 1640
    draw.rounded_rectangle([lx - 32, ly - 18, lx + lw + 32, ly + lh + 24], radius=20, fill=(10, 14, 24, 210))
    draw.text((lx + 3, ly + 3), caption, font=f_cap, fill=(0, 0, 0, 255))
    draw.text((lx, ly), caption, font=f_cap, fill=(255, 230, 0, 255))

    ov.save(out_png)

def main():
    gen_tts()
    clips = []
    durs = []
    for i, s in enumerate(SCENES):
        mp3 = os.path.join(WORK_DIR, f"scene_{i}.mp3")
        dur = get_duration(mp3) + 0.35
        durs.append(dur)
        ov_png = os.path.join(WORK_DIR, f"ov_{i}.png")
        make_overlay(s["badge"], s["caption"], ov_png)

        clip = os.path.join(WORK_DIR, f"clip_{i}.mp4")
        frames = int(dur * 30)

        if s["mode"] == "scroll_long":
            # Smooth vertical scroll through the long settings screenshot
            vf = (
                f"[0:v]scale=1080:-1,crop=1080:1920:0:'(ih-1920)*(t/{dur:.2f})'[bg];"
                f"[bg][1:v]overlay=0:0,format=yuv420p"
            )
        elif s["mode"] == "zoom_in":
            vf = (
                f"[0:v]scale=1200:2133:force_original_aspect_ratio=increase,crop=1200:2133,"
                f"zoompan=z='min(zoom+0.0025,1.18)':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30[bg];"
                f"[bg][1:v]overlay=0:0,format=yuv420p"
            )
        elif s["mode"] == "zoom_out":
            vf = (
                f"[0:v]scale=1200:2133:force_original_aspect_ratio=increase,crop=1200:2133,"
                f"zoompan=z='max(1.18-0.0025*on,1.0)':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30[bg];"
                f"[bg][1:v]overlay=0:0,format=yuv420p"
            )
        else:  # pan_up
            vf = (
                f"[0:v]scale=1200:2133:force_original_aspect_ratio=increase,crop=1200:2133,"
                f"zoompan=z='1.12':d={frames}:x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*(1-on/{frames})':s=1080x1920:fps=30[bg];"
                f"[bg][1:v]overlay=0:0,format=yuv420p"
            )

        vf_full = vf + "[vout]"
        subprocess.run([
            "ffmpeg", "-y", "-loop", "1", "-i", s["img"], "-i", ov_png, "-i", mp3,
            "-filter_complex", vf_full,
            "-map", "[vout]", "-map", "2:a",
            "-c:v", "libx264", "-preset", "fast", "-crf", "20",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.2f}", clip
        ], check=True)
        clips.append(clip)

    # Smooth xfade transitions between clips
    final_mp4 = os.path.join(OUT_DIR, "antigravity_mobile_pro_reel.mp4")
    t0 = durs[0] - 0.35
    t1 = t0 + durs[1] - 0.35
    t2 = t1 + durs[2] - 0.35
    fc = (
        f"[0:v][1:v]xfade=transition=slideleft:duration=0.35:offset={t0:.2f}[v01];"
        f"[v01][2:v]xfade=transition=slideup:duration=0.35:offset={t1:.2f}[v012];"
        f"[v012][3:v]xfade=transition=wipeleft:duration=0.35:offset={t2:.2f},format=yuv420p[vout];"
        f"[0:a][1:a]acrossfade=d=0.35[a01];"
        f"[a01][2:a]acrossfade=d=0.35[a012];"
        f"[a012][3:a]acrossfade=d=0.35[aout]"
    )
    subprocess.run([
        "ffmpeg", "-y",
        "-i", clips[0], "-i", clips[1], "-i", clips[2], "-i", clips[3],
        "-filter_complex", fc,
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "19",
        "-c:a", "aac", "-b:a", "192k",
        final_mp4
    ], check=True)
    print("DONE_PRO:", final_mp4)

if __name__ == "__main__":
    main()
