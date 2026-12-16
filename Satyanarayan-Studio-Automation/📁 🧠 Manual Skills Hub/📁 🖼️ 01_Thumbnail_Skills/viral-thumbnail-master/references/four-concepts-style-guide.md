# 4-concept style guide, format composition and quality checklist

Source: aabrole/claude-video-thumbnail-skill (MIT), trimmed. The original generates images through a Gemini API key; here only the strategy, style guide, prompt template and checklists are kept.

## Thumbnail Strategy

Before touching any design tool, internalize the psychology of how viewers decide to click. Every thumbnail needs to win a 1-2 second decision loop.

### The 3-Step Viewer Psychology Flow

Viewers don't just "see thumbnail → click." The actual decision happens in three rapid steps:

1. **Visual Stun Gun** — Something in the thumbnail stops the scroll. The viewer switches from passive scanning to active comprehension. Your thumbnail needs to visually pop enough to trigger this.
2. **Title Value Hunt** — The viewer looks at the title (or caption, in the case of shorts) to understand what it's about and whether it's worth their time. They're hunting for a desire loop (educational: "will this help me?") or interest loop (entertainment: "what happens next?").
3. **Visual Validation** — The viewer goes BACK to the thumbnail to confirm the title's promise. If the thumbnail supports the title's promise and they trust it, they click (or keep watching, for shorts).

**The flow is: Thumbnail → Title → Thumbnail.** If the thumbnail doesn't pop, they never see the title. If the title promise is weak, they look but don't click. If the thumbnail doesn't reinforce the title, they bounce.

### Thumbnail + Title Relationship

The thumbnail and title are a package. Critical rules:
- **Thumbnail text must COMPLEMENT the title, never repeat it.** The thumbnail is an additional surface to add trust and clarity. If the title says "How to Write a Killer Script" the thumbnail text should NOT say "Script Writing" — it should say something like "basically cheating" that reinforces the feeling/promise.
- **Thumbnail text should trigger the pain or the solution** — remind them of the problem you're solving OR hint at the transformation they'll get.
- Think of it as: title communicates the WHAT, thumbnail communicates the FEELING.

### Desire Loop Framework

Before designing, define the desire loop for this specific video:
- **What is the core desire?** (making money, saving time, growing faster, building something cool)
- **What is the specific pain point?** (growing too slow, can't code agents, wasting time on manual work)
- **What is the solution/transformation?** (a method, a tool, a framework that solves the pain)
- **What is the curiosity loop?** ("If I click, will I be able to ___?")

Every element in the thumbnail should serve this desire loop.

### The 7 Visual Stun Gun Elements

**Use a maximum of 3 per thumbnail.** Thumbnails are small — especially on mobile, and especially for shorts. Too many elements and nothing is comprehensible.

1. **Color contrast** — Vivid/bright colors that pop against the background.
2. **Large face with emotion** — A recognizable person OR an unknown face with a strong, clear emotion. For smaller channels, emotion matters more than recognition.
3. **Visually compelling graphic** — A visual that draws attention through bright colors, interesting design, or optical patterns. Should immediately represent the desire loop.
4. **Big text, numbers, or dollars** — Large, round numbers in huge font. Brains are magnets to these. Underline or highlight key numbers for emphasis.
5. **Red circles or arrows** — Literally aim attention where you want it. Use sparingly and intentionally.
6. **Aesthetic imagery** — Cinematic, symmetrical, soothing visuals.
7. **Design collage** — Words, numbers, or icons surrounding the subject. Creates energy and density.

### 3 Composition Types

- **Symmetrical** — Main subject centered, both sides relatively balanced
- **Asymmetrical (Rule of Thirds)** — Subject offset to one side (~1/3), remaining space filled with visual elements
- **A→B Split** — Screen split showing a transformation, before/after, or contrast

### Graphic Element Selection

When choosing a graphic/visual element, it should represent the desire loop in one of four ways:
1. **End state** — Show what they want (e.g., PayPal screenshot with earnings, YouTube plaque)
2. **Process visualization** — Show the method/process they'll learn
3. **Before → After** — Show the transformation
4. **Anti-state / Pain point** — Remind them of the pain you're solving

---

## Format-Specific Composition

The psychology and desire-loop framework is the same for both formats. The **composition** is different.

### Long-Form (16:9 Horizontal)

- **Person:** Right side of frame, ~40% of width. Shoulders-up or waist-up.
- **Visual elements:** Left side of frame. Slightly layered/overlapping for depth.
- **Text:** Upper area or integrated into the composition. Large, bold, readable.
- **Bottom-right corner:** Keep clear — YouTube's video timestamp overlay covers this area.
- **Size test:** Every element must be legible at 320x180px (mobile thumbnail size).

### Short-Form (9:16 Vertical)

Shorts/Reels/TikTok covers behave differently from horizontal thumbnails:

- **UI overlays eat real estate.** On Shorts and Reels feed views, large parts of the frame are covered by the app's UI: like/comment/share buttons on the right side, caption + channel info at the bottom, progress bar at the top. **Keep the top 12% and bottom 25% of the frame clear of critical elements.**
- **Person:** Centered or slightly offset. The person usually goes in the upper-middle or middle, NOT the bottom (caption area) and NOT the top (where channel name and Shorts icon sit).
- **Visual elements:** Above or beside the person, still in the "safe zone" (middle 60-70% of vertical space).
- **Text:** If used, keep it LARGE and in the middle third — avoid the top and bottom bands entirely. Shorter words than horizontal (1-3 words max works best).
- **Right side:** Right-edge icons on Shorts/Reels cover ~15% of the right side. Don't put faces or critical text there.
- **Aspect ratio:** 9:16 (720x1280 minimum). On YouTube, a vertical cover image is also what shows up as the Short's preview card — so it doubles as a feed thumbnail.
- **Feed vs. player:** When scrolling, users see the vertical cover briefly before the video auto-plays. It needs to stop the scroll in under a second. Bigger elements, louder contrast, less text than horizontal.

**The simplest mental model:** imagine the 9:16 frame split into thirds vertically. Top third = mostly clear (UI). Middle third = hero zone (face + main graphic + text). Bottom third = mostly clear (caption/UI).

---


## Style Guide

The default style is professional, high-contrast, and designed to stand out in feed. If a `brand-style.md` file exists in this skill directory, the generator auto-appends it to every prompt — use that to lock in your own brand colors, typography, and visual identity.

### Composition (Long-Form 16:9)
- **Person:** Right side of frame, taking up ~40% of width. Shoulders-up or waist-up. Slightly angled toward camera or toward the visual elements. Natural, dramatic lighting on face.
- **Face emotion:** Must match the feeling the viewer would have watching the video. For smaller channels, emotion > recognition.
- **Visual elements:** Left side of frame. App icons, dashboards, screenshots, data visualizations, or relevant imagery. Slightly layered/overlapping for depth.
- **Icons/logos:** Upper-left area, floating with subtle shadows. Often with a "+" symbol between them to suggest integration.
- **Text (if any):** Bold, large, readable. Usually upper area or integrated into the composition. White against the dark background. Must complement (not repeat) the video title.
- **Bottom-right corner:** Keep clear — YouTube's timestamp overlay covers this area.
- **Element count:** Maximum 3 distinct elements.
- **Size test:** Every element must be legible at 320x180px.

### Composition (Short-Form 9:16)
- **Person:** Middle third of frame vertically, centered or slightly offset horizontally. Face should be LARGER than in a horizontal thumbnail — shorts feed plays at full height.
- **Visual elements:** Stacked above or beside the person in the middle band. Less room for layering, so go bolder with fewer elements.
- **Text:** Middle third only. LARGE, 1-3 words max. Never in the top 12% (Shorts/Reels header UI) or bottom 25% (caption area).
- **Safe zones:**
  - Top 12% = channel/Shorts header
  - Bottom 25% = caption + title
  - Right ~15% = like/comment/share buttons
- **Element count:** Maximum 2-3 elements. Vertical covers have even less room than horizontal.

### Background (Both Formats)
- **Never a solid black void.** Use a darkened real-world scene or environment relevant to the topic. If the video is about Paris, the background should be a darkened moody Paris cityscape — not a black background with an Eiffel Tower graphic floating on it.
- Dark and moody overall. Cinematic color grading, not solid fills.
- Color tone: dark, desaturated, with the primary color being near-black `#0A0B12` equivalent — but achieved through darkening a real scene, not a flat color.
- Never bright, white, or pastel.
- Subtle gradient, texture, or environmental detail to add depth.
- No glow effects. Use subtle highlights, borders, and accent elements for depth.

### Color Palette
- **Background:** Darkened real-world scene or environment.
- **Accent colors:** Pick what fits the video topic and creates visual contrast. Bright, saturated accents work best against dark backgrounds.
- **Text:** White `#FFFFFF` is the default. Bold accent color sparingly for a single emphasized word.
- **High contrast** between foreground elements and dark background is critical.
- When varying the 4 concepts, explore different color palettes across them. Try warm tones (orange, red, gold), cool tones (blue, cyan, purple), and neutral high-contrast (white + dark).
- **Semantic colors:** Green = good/positive outcomes. Red = bad/negative outcomes.
- **Competitor contrast awareness:** Most AI/dev content uses dark, muted themes. Differentiate through bold text sizing, high saturation accent colors, and vivid contrast.

### Typography
- **Headlines:** Bold, heavy sans-serif. Describe as "bold, heavy, modern sans-serif font" in prompts.
- **Accent text:** Medium-weight serif italic. Describe as "elegant serif italic" in prompts.
- **Playful accents:** Hand-drawn comic style. Use sparingly.
- Note: Gemini can't render specific fonts. Describe the *style* in prompts. Exact fonts can be composited in post-production.

### Text on Thumbnails
- **Long-form:** Maximum 3-5 words. Fewer is better.
- **Short-form:** Maximum 1-3 words. Even fewer is better.
- Must be readable at small size (320x180 for horizontal, 180x320 for vertical).
- Do NOT overlap text with the person's face.
- **Must complement the title, never repeat it.**
  - Good: Title = "How to Write a Killer Script" → Thumbnail text = "basically cheating"
  - Bad: Title = "How to Write a Killer Script" → Thumbnail text = "Script Writing Guide"
- Big, round numbers are attention magnets — use them when relevant.
- Underline or highlight key words/numbers for extra emphasis.

### Technical Specs
- **Aspect ratio:** 16:9 (long-form) or 9:16 (short-form)
- **Minimum resolution:** 1280x720 (horizontal) or 720x1280 (vertical)
- **Output format:** PNG

---

## Prompt Template

Use this as a starting point for each of the 4 concepts. Customize heavily — each concept should feel like a different design direction, not a minor tweak. The template below is for long-form; for short-form, swap the composition section (see below).

```
A professional video thumbnail in {16:9 / 9:16} aspect ratio.

ATTACHED IMAGES:
- Image 1 (headshot): Reference photo of the person to include. Use their exact likeness.
{reference_image_descriptions}

PERSON:
Use the likeness from the headshot (Image 1).
[Long-form]: Place them on the right side of the frame, taking up approximately 40% of the width. Show them from the waist up or shoulders up.
[Short-form]: Place them centered horizontally, in the middle third of the frame vertically. Face should be clearly visible and larger than for a horizontal thumbnail. Keep the top 12% and bottom 25% of the frame clear of the person and any critical elements.
Dramatic, natural lighting on their face with the dark background behind them. They are looking [toward the camera / slightly toward the visual elements]. Their expression is [confident / excited / curious / serious].

BACKGROUND:
Dark, moody, cinematic background — NOT a solid black void. Use a darkened real-world scene or environment relevant to the video topic. The scene should feel like dramatic night photography or heavy cinematic color grading — dark overall but with real environmental detail, texture, and depth. {color_direction} color tones. No glow effects. No bright or white backgrounds, and never a flat solid-color void.

VISUAL ELEMENTS:
[Long-form]: Place on the left side of the frame, slightly layered/overlapping for depth.
[Short-form]: Stack above or beside the person in the middle third. Keep clear of top 12%, bottom 25%, and right 15%.
{visual_elements_description}
When referencing attached images, be explicit: "Use the [logo/screenshot/icon] from Image N as the [element description], placed in [position]."

TEXT:
"{thumbnail_text}" in bold, large, white text.
[Long-form]: Placed {text_position}.
[Short-form]: Placed in the middle third only. Larger and with fewer words than a horizontal thumbnail.
Clean, heavy, modern sans-serif font. High contrast against the dark background. Must be clearly readable. Default to white for all text — use a bold accent color only for a single emphasized word if needed.

STYLE:
Professional, high-contrast, clean design. Dramatic lighting on the person. Subtle depth with layered elements. Polished and modern — not cluttered.
```

**Reference image description format** — list each reference image passed via `--reference` with what it is and how to use it:
```
- Image 2 (Claude Code logo): The official Claude Code terminal icon. Use this as the app icon in the upper-left area.
- Image 3 (Cursor IDE screenshot): A screenshot of the Cursor code editor. Use this as the dashboard/UI element on the left side.
```

### Ideas for Varying the 4 Concepts

To make each concept genuinely different, vary along these axes:

| Dimension | Concept A | Concept B | Concept C | Concept D |
|-----------|-----------|-----------|-----------|-----------|
| **Desire loop angle** | End state (show the result) | Process (show the method) | Before → After (transformation) | Pain point (show the problem) |
| **Visual focus** | App icons + logo | Dashboard/data | Code/terminal | Product mockup |
| **Text** | Punchy feeling word (complements title) | No text (visual only) | Big number or dollar amount | Pain-trigger word |
| **Colors** | Dark + warm accent (orange, gold) | Dark + cool accent (blue, cyan) | Dark + bold red/magenta | Dark + white/minimal + high contrast |
| **Person emotion** | Confident smile (success) | Shocked/surprised (discovery) | Curious, pointing (teaching) | Serious, direct (authority) |
| **Layout** | Asymmetrical (rule of thirds) | Symmetrical (centered) | A→B split (transformation) | Minimal, lots of negative space |
| **Stun gun elements** | Face + graphic + text | Face + big number | Face + collage design | Compelling graphic + text (no face) |

---

## Quality Checklist

Run through this after every generation:

### Technical Quality
- [ ] **Person is recognizable** — face is clear, well-lit, not distorted
- [ ] **Person is positioned correctly** — right side for long-form, middle third for short-form
- [ ] **Face has clear emotion** — matches the feeling a viewer would have watching the video
- [ ] **Background is dark** — moody, not bright or distracting, and uses a real scene (not a solid void)
- [ ] **Visual elements are present** — icons, dashboards, or other relevant elements
- [ ] **3 elements max** — not overcrowded
- [ ] **Text is readable** at the smallest display size for the format
- [ ] **Text doesn't overlap the face**
- [ ] **UI safe zones respected**
  - Long-form: bottom-right clear of YouTube timestamp overlay
  - Short-form: top 12%, bottom 25%, and right 15% clear of critical content
- [ ] **High contrast** — foreground elements pop against the background
- [ ] **Correct aspect ratio** — 16:9 for long-form, 9:16 for short-form
- [ ] **Clean composition** — not cluttered, clear visual hierarchy

### Psychology Flow Check (the 3-step gut check)
- [ ] **Visual Stun Gun** — would this stop a scrolling thumb? Does it pop in a feed of competitor thumbnails?
- [ ] **Title Value Hunt** — does it make you curious enough to read the title?
- [ ] **Visual Validation** — after reading the title, does the thumbnail REINFORCE the promise?

### Strategic Check
- [ ] **Thumbnail text complements the title** — adds new information or feeling, doesn't repeat
- [ ] **Desire loop is clear** — visuals represent the end state, process, transformation, or pain point
- [ ] **Emotion is intentional** — face expression, color choices, and text all serve the same direction
- [ ] **Stands out from competitors** — would this catch your eye against similar content in the feed?

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| "Could not process image" when reading downloaded reference | The downloaded file is HTML, not an image — the site blocked hotlinking. Run `file <path>` to confirm. Delete it and download from a different source (Wikipedia, GitHub raw, or official press kit). |
| search_examples.py "out of credits" or "Invalid API key" | Scrape Creators API needs credits topped up. Skip Step 1b and generate without `--examples` — it's enhancement, not required. |
| No image returned | Simplify the prompt. Remove any potentially flagged content. Try again. |
| Person doesn't look like the headshot | Add more explicit instruction: "Use the exact likeness from the attached reference photo." Try a different headshot with clearer lighting. |
| Text is garbled or unreadable | Gemini's text rendering isn't perfect. Consider generating without text and adding it in post-production (Figma, Canva, etc.). |
| Wrong aspect ratio | Pass `--aspect-ratio 9:16` for vertical thumbnails. If the output looks wrong, check the saved file dimensions. |
| Short-form elements overlap with Shorts UI | The prompt didn't enforce safe zones — be explicit about keeping the top 12% and bottom 25% clear. |
| API error or timeout | Check that GEMINI_API_KEY is set. Check internet connection. Try again — API calls can intermittently fail. |
| One of the 4 fails | The other 3 still save fine. Re-run just the failed one. |

---

## Output Format

Use today's date (YYYY-MM-DD format) for the date folder. For example, if today is 2026-02-18, the output goes in `workspace/2026-02-18/thumbnails/`.

Each video topic gets its own folder under `workspace/{today}/thumbnails/`. Suggested naming convention to tell long-form and short-form outputs apart:

```
workspace/{today}/thumbnails/{video-slug}-horizontal/    # long-form 16:9
  a.png  b.png  c.png  d.png  comparison.png  v2.png ...

workspace/{today}/thumbnails/{video-slug}-shorts/        # short-form 9:16
  a.png  b.png  c.png  d.png  comparison.png  v2.png ...
```

The scripts create directories automatically via `mkdir -p`.
