#!/usr/bin/env python3
"""
Interactive or CLI Prompt Customizer for Raw-to-Vox Mixed-Media Videos
Generates the exact production-ready prompt formatted for Google Gemini, Google Flow, or DomoAI.
"""
import sys

TEMPLATE = """Edit this uploaded video into a high-energy, viral AI explainer with premium mixed-media motion graphics.

Keep my face, body proportions, skin texture, hair, clothing, gestures, movement, lip sync, timing, original voice, camera framing, and audio exactly the same. I must remain completely photorealistic. Never turn me into a cartoon, illustration, CGI, or animated character.

The edit should feel like a premium commercial made by an award-winning motion designer, combining paper collage, magazine editorial design, kinetic motion graphics, and stop-motion animation.

SPOKEN LINE
"{spoken_line}"

EDITING STYLE
The entire edit should be extremely dynamic.
There should be a new visual animation, transition, or graphic every 0.2–0.5 seconds.
Nothing should remain static.
Everything around me should constantly move, transform, reveal, tear, slide, rotate, bounce, pop, or animate.

FOREGROUND
Cut me out with a rough handcrafted paper-cut edge.
Add a subtle white outline and realistic paper shadow for depth.
Keep my face, eyes, mouth, and hands completely visible throughout the video.
Never cover them with graphics or text.

BACKGROUND
Completely replace the original background.
Create a layered mixed-media collage using:
- Crumpled paper
- Torn newspaper
- Magazine clippings
- Cardboard textures
- Notebook paper
- Masking tape
- Sticky notes
- Paper strips
- Paint strokes
- Halftone dots
- Comic textures
- Cut paper shapes
- Ink splashes
- Editorial paper layouts

The background should constantly evolve through:
- Paper tears
- Fold animations
- Sliding layers
- Rotating paper pieces
- Sticker reveals
- Flip transitions
- Shape morphs
- Paper explosions
- Animated texture swaps

MOTION GRAPHICS
Continuously animate around me using:
- Hand-drawn arrows
- Circles
- Underlines
- Scribbles
- Lightning bolts
- Stars
- Comic burst shapes
- Sticker graphics
- Tape pieces
- Paint splashes
- Ink marks
- Halftone bursts
- Brush strokes
- Paper labels
- Doodle animations

COLOR PALETTE
Use bold editorial colors:
- Electric Blue
- Vibrant Orange
- Deep Navy
- Off White
- Black
Keep blue and orange dominant.
Use strong contrast with a clean, modern, playful aesthetic.

TEXT POP-UPS (STRICT)
Add EXACTLY these five text pop-ups in this order, each appearing once when I say the corresponding phrase:
1. "{kw1}"
2. "{kw2}"
3. "{kw3}"
4. "{kw4}"
5. "{kw5}"

These are the ONLY text elements allowed anywhere in the video.
Do NOT generate captions.
Do NOT transcribe my speech.
Do NOT add subtitles.
Do NOT add any additional words or labels.

CAMERA EFFECTS
Add:
- Punch zooms
- Fast push-ins
- Quick pull-outs
- Impact shakes
- Slight handheld movement
- Speed ramps
- Freeze frames
- Light chromatic aberration
- Tiny glitch flashes
- Film grain
- Motion blur only during transitions

OVERALL FEEL
The final result should feel like a viral Instagram Reel created by a top motion design studio, similar to high-end creators like Ali Abdaal, Iman Gadzhi, MagnatesMedia, or premium AI commercial ads.
It should immediately grab attention, maintain constant visual momentum, and look handcrafted, energetic, and expensive while keeping me perfectly realistic and unchanged.
"""

def main():
    spoken = sys.argv[1] if len(sys.argv) > 1 else "भाई, अगर आप अभी भी अपने एडिटर को पैसे दे रहे हो, तो आप लिटरली अपने पैसे को आग लगा रहे हो..."
    kws = sys.argv[2:7] if len(sys.argv) >= 7 else ["EDITOR", "🔥 MONEY", "AI EDITED", "AI", "SIMPLE PROMPT"]
    while len(kws) < 5:
        kws.append(f"KEYWORD {len(kws)+1}")
        
    prompt = TEMPLATE.format(
        spoken_line=spoken,
        kw1=kws[0], kw2=kws[1], kw3=kws[2], kw4=kws[3], kw5=kws[4]
    )
    print(prompt)

if __name__ == "__main__":
    main()
