# MrBeast thumbnail teardown + natural (unedited-looking) photo

Source: a screenshot of the MrBeast channel page (about 20 recent thumbnails, low resolution) that the user supplied, plus the rules in packaging-rules.md. Observations below are what is visible in that screenshot, not guesses about private data.

## Patterns seen again and again

1. **Big face, hard crop.** Face fills 30-50% of the frame, often cut by the left or right edge, wide-open eyes and mouth, looking at the camera or at the object.
2. **Number in a corner.** "$1" top-left against "$100M" or "$1B" top-right; "DAY 6", "DAY 111", "DAY 0" top-right; "100 COPS". The number is the story. Text is 1-3 words, huge, white with a dark outline.
3. **Two-sided contrast.** Cheap vs luxury shown as two objects, for example a rusty old car on one side and a glowing yellow supercar on the other, so the gap reads in one glance.
4. **One giant stakes object.** A yacht, a Tesla-like car, a pyramid of cash, a police-car wall, a mansion. The object is sharp and fills the other half of the frame.
5. **Real, bright, saturated scene.** Blue sky, green jungle, red jacket, yellow car, cash green. Background is a real place with depth, slightly darker or blurred behind the subject so the face pops.
6. **Crowd as proof of scale.** Many people in matching outfits or a stadium shows "100 / 50 people" without any text.
7. **Danger or surprise detail.** A snake, a deer in a ruined city, a timer "00:00", an animal beside the subject adds a second reason to click.
8. **Collab thumbnails.** Two or three faces plus a big title strip; faces stay large and equal in energy.
9. **Clean hierarchy.** Face, then the number, then the object. Nothing else.

## Recipe in one line

Face on one third (strong emotion) + giant stakes object on the other + one big number in a top corner + saturated real background.

## Making the user's photo look natural, not "edited"

The user wants their real photo to look like it belongs in the scene, like the thumbnails above, not like a cut-out sticker.

- Never change the real face or body: keep identity exact; generate or choose the world around it.
- **Match light direction.** If the sun or key light in the scene is from the right, the face needs light from the right. Add a thin rim light on the shoulder and hair edge in the scene's color (warm for sunset, cyan for water, red for danger).
- **Match color.** Grade photo and background together: same white balance, same contrast, slightly lifted shadows. Avoid a bright studio face over a dark moody scene.
- **Edges.** Soft 1-2 px feather on the cut-out, no halo, keep fine hair; blur the background a little behind the subject.
- **Perspective and lens.** Use a close, slightly wide-angle camera feel for the face, chest-up, with the object clearly behind or beside.
- **Grounding.** Add a soft contact shadow or light spill from the object onto the subject (gold glow from cash, blue from water).
- **Skin.** Keep natural texture. Avoid heavy smoothing or plastic skin; do a small contrast and sharpness boost only.
- **Expression.** Pick a real, readable expression the user can actually do: shock, joy, fear, determination. Ask for a new photo only if the current one is flat; otherwise work with it.
- **One consistent look** across the three variants for the same video so the photo feels like part of the scene.

## Prompt snippet for a photo reference (Nano Banana Pro, ChatGPT images)

"The first image is the creator. Keep the exact face, hairstyle and body unchanged. Place them chest-up on the left third, same expression as the photo but slightly more intense, lit by [scene light direction] with a [color] rim light. Behind them: [giant stakes object] on the right two thirds, [saturated real location], slightly blurred. Cohesive color grade, natural skin texture, soft contact shadow, photorealistic, 16:9, no text, keep the bottom-right corner empty."
