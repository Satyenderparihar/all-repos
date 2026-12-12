# 🎯 Image to JSON Prompt, Side-View Turnaround & Ad Creatives Blueprint

> **Inspired by**: Instagram Reel `@vidit.creates` (`DbwFowCSj_y`)  
> **Core Pipeline**: Multimodal Reverse Engineering -> Multi-Angle Profile Matrix -> Direct-Response Ad Creatives

---

## 1. Vision-to-JSON Master Prompt
Send any reference image to a Vision LLM (Gemini 1.5/2.0, GPT-4o, Claude 3.5 Sonnet) with the following system instruction:

```markdown
Analyze the input image and extract its complete visual parameters into a strict JSON format.
Capture subject, materials, colors, camera angle, lens, lighting, environment, and aesthetic style.
Output ONLY valid JSON.
```

### Extracted JSON Blueprint Schema
```json
{
  "subject": {
    "name": "Luxury Matte Black Wireless Headphones",
    "materials": ["anodized aluminum", "polycarbonate", "memory foam leather ear cushions"],
    "colors": ["#1A1A1A matte black", "#C5A059 champagne gold accents"],
    "branding": "minimalist debossed metallic logo on ear cup"
  },
  "camera": {
    "shot_type": "Studio Product Hero Shot",
    "angle": "Eye-level 45-degree isometric perspective",
    "lens": "85mm f/2.8 Macro",
    "focus": "Pin-sharp on metallic pivot hinge with subtle falloff"
  },
  "lighting": {
    "setup": "Commercial Studio Three-Point Lighting",
    "key_light": "Soft diffused softbox at 45 degrees",
    "rim_light": "Crisp golden edge light defining silhouettes",
    "shadows": "Subtle, soft-contact grounding shadows"
  },
  "environment": {
    "background": "Minimalist gradient concrete studio backdrop",
    "props": ["floating soundwaves", "sleek acrylic pedestal"]
  },
  "style": {
    "aesthetic": "Commercial Tech Editorial",
    "rendering": "Photorealistic, Octane Render style, 8K"
  }
}
```

---

## 2. Multi-Angle & Side-View Prompt Matrix

Modify the `camera.angle` parameter to generate 100% consistent views across Midjourney v6, Flux.1, or Google Flow:

### A. 90° Strict Lateral Profile (Side View)
```json
{
  "prompt": "Strict 90-degree lateral side view of luxury matte black wireless headphones. Profile silhouette showing ear-cup thickness, headband arc, and champagne gold hinge accents. Neutral grey studio background, crisp rim lighting, perfectly horizontal perspective, orthographic framing, zero perspective distortion.",
  "negative_prompt": "angled view, front view, 3/4 perspective, cropped, distorted headband",
  "aspect_ratio": "1:1"
}
```

### B. Complete 4-Angle Turnaround Sheet
```json
{
  "prompt": "Multi-view product turnaround sheet of the wireless headphones on a single canvas: Front view, 90-degree left side profile, 90-degree right side profile, and rear view. Consistent scale, uniform studio lighting, clean white background, industrial design portfolio format.",
  "negative_prompt": "inconsistent scale, perspective skew, shadows overlapping, messy layout",
  "aspect_ratio": "16:9"
}
```

### C. 45° Hero Dynamic Floating Shot
```json
{
  "prompt": "Dynamic 45-degree angle floating shot of matte black headphones hovering over a dark podium. One ear cup angled toward camera showing plush memory foam interior. Dramatic golden rim lighting, sleek dark moody atmosphere.",
  "negative_prompt": "flat lighting, washed out, blurry text, noisy background",
  "aspect_ratio": "4:5"
}
```

---

## 3. High-Converting Ad Creative Framework

| Ad Format | Visual Framing | Headline & Hook | CTA |
| :--- | :--- | :--- | :--- |
| **Feed 4:5 Feature Callout** | 90° Side Profile + Exploded callouts (Battery, Titanium Drivers) | *Redefining Comfort. Engineered to the millimeter.* | **Shop Now (20% Off Launch)** |
| **Reel 9:16 Scroll-Stopper** | 3-Second Snap Zoom (Front -> 90° Side Profile -> Macro Hinge) | *Why standard headphones hurt your ears.* | **Swipe Up for Sound Test** |
| **Story Spec Comparison** | Side-by-Side Silhouette (Bulky Competitor vs. Slim Profile) | *Heavyweight sound. Zero bulk.* | **Claim Yours Today** |
