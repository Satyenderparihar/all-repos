# 🧠 Master System Prompt: Vision to JSON Parameter Extraction

## System Instruction
```markdown
Analyze the input image and extract its complete visual parameters into a strict JSON format.
Capture subject, materials, colors, branding, camera angle, lens specs, lighting setup, environment, and aesthetic style.
Output ONLY valid JSON adhering strictly to the schema below.
```

## JSON Schema Target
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
    "focus": "Pin-sharp on metallic pivot hinge with subtle foreground falloff"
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
    "rendering": "Photorealistic, Octane Render style, 8K, uncompressed"
  }
}
```
