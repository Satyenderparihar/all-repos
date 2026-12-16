# Reel / Shorts cover (9:16) from the user's own photo (v6)

Source: the user's "REEL COVER PROMPT" (Master Prompt by Anuj Rathore), adapted. Use whenever the user says reel cover, reel thumbnail, Shorts cover, Instagram cover, 9:16, vertical thumbnail. Long-form 16:9 stays on the normal flow.

## Route A: one paste-ready AI prompt (Gemini / Nano Banana, ChatGPT, any image tool with the photo attached)

Fill the TITLE and the OBJECT line, change nothing else:

```
Create a high-quality 9:16 reel thumbnail using my uploaded image. Crop the frame to show only up to the waist or mid-chest. Do not alter my face in any way, including expression, jawline, eyes, or facial structure. Keep my face completely natural and realistic. Remove the existing background and replace it with a cinematic, softly blurred professional background that matches the video topic. Add a subtle glow behind my head along with a light vignette around the edges. Use the video title: "<VIDEO TITLE>" as context. Automatically place a relevant object in my hand based on the topic (<OBJECT or "choose the best one">). Include bold, clean thumbnail text limited to 3 to 6 words: "<TEXT>". Highlight the most important keyword "<KEYWORD>" in yellow, while keeping the remaining text in white. Ensure the design looks clean, modern, professional, and attention-grabbing. Avoid clutter. Make the object slightly glowing and keep it prominently focused in the foreground.
```
Tips: after generation check the spelling of the text and that the face is unchanged; if the tool alters the face or misspells, use Route B (text and light are exact there). Keep the bottom 22%, top 12% and right 14% free of key content (Reels UI), and keep face + keyword inside the center 3:4 area (profile grid crop).

## Route B: local script (exact spelling, face untouched)

```
python3 scripts/reel_cover.py me.jpg cover.png --text "UPSCALE BLURRY IMAGES TO 4K" --keyword 4K --mood tech
python3 scripts/reel_cover.py me.jpg cover.png --text "..." --keyword X --bg-image office.jpg --object phone.png --object-pos 0.72,0.62,0.30
```
It crops 9:16 to mid-chest (`--frame waist` for more body), cuts you out (rembg if installed, else GrabCut), builds a blurred cinematic background (`--mood tech|money|fitness|edu|food|creator|dark`, or your own `--bg-image`, blurred and darkened), adds glow behind the head, rim light and vignette, places an optional object PNG with a soft glow, then 3-6 bold words (white, keyword in yellow gradient, soft shadow, no outline). Writes `<out>_safe.png` showing Reels UI zones (red) and the 3:4 grid crop (dark bands). 4K: `--size 2160x3840`. Needs `pip install pillow numpy opencv-python rembg onnxruntime`.
The object in the hand is the one thing a script cannot invent: either give a transparent PNG (`--object`), or run Route A and let the AI add it, then add the text with the script (`--no-model` is not needed; pass the AI image as the photo).

## Object-in-hand picker (match the topic, one object, big, slightly glowing)
| Topic | Object |
| --- | --- |
| phone, apps, AI tools, editing | phone showing a glowing screen |
| audio, podcast, voice, singing | studio microphone |
| laptop, coding, no-code, automation | open laptop or tablet |
| photo, 4K, camera, video | camera or ring light |
| money, trading, business | cash fan, gold coin, or phone with green chart (no real brand UI) |
| fitness | dumbbell or shaker bottle |
| food | the dish or ingredient |
| study, exams | book or notebook |
| gaming | controller |
| none fits | a glowing icon card of the topic (invented, no real logos) |

## Text rules for reel covers
3-6 words (Hinglish or English, one script), ONE yellow keyword (the number, FREE, 4K, SACH), the rest white, 2-3 stacked lines, text at 60-68% height (below the face, above the bottom UI zone), never over the face. Do not repeat the caption. Score lines with `python3 scripts/textcraft.py score "..."`.

## Check before posting
Face natural (no AI smoothing), keyword readable at thumbnail size, object clear, nothing in the red zones of `_safe.png`, background matches the topic and is quieter than the face, every promise true in the video.
