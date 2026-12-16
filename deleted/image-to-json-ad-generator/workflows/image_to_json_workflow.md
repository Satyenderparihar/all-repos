# 🛠️ Image to JSON Visual Reverse-Engineering Workflow

This workflow reverses any product or scene photograph into structured, machine-actionable JSON parameters.

```
[Reference Image]
       │
       ▼
[Multimodal Vision LLM] ─── (System Prompt: 01_system_prompt_vision_to_json.md)
       │
       ▼
[Structured Blueprint JSON]
       │
       ├───> Modify camera.angle = "90° Lateral Profile" ───> [Side View Render]
       ├───> Modify camera.angle = "4-Angle Grid"        ───> [Turnaround Sheet]
       └───> Feed to Direct-Response Engine               ───> [Ad Creative Suite]
```

### Steps:
1. **Input Reference Photo**: Pass the image to Vision Extractor (`python scripts/vision_extractor.py <path_to_image>`).
2. **Schema Validation**: Verify that subject materials, color hex codes, and camera settings are parsed cleanly.
3. **Generate Multi-Angle Prompts**: Execute `python scripts/engine.py` with the parsed subject and materials.
4. **Render in Image Generators**: Paste generated prompts into Google Flow, Midjourney v6, Flux.1, or Stable Diffusion.
