# 🎯 Image to JSON & Multi-Angle Ad Generator

A developer utility to reverse-engineer product images into structured JSON schemas, generate multi-angle camera prompts, and compose direct-response advertising creatives.

---

## 🌟 Key Features

- **Multimodal Visual Parameter Extraction**: Converts product photographs into strict JSON parameters (materials, lighting, camera angles, color palette).
- **Multi-Angle Camera Matrix**: Produces prompts for 90° side profiles, 4-angle turnaround sheets, dynamic low-angle hero shots, and overhead knolling flatlays.
- **Direct-Response Ad Copy Frameworks**: Synthesizes ad copy and storyboards for social feed posts (4:5), vertical reels (9:16), and comparison stories.
- **Cross-Platform Compatibility**: Fully compatible with Linux, macOS, Windows, and Android Termux environments.

---

## 🚀 Quick Start

### 1-Click Installation

**Linux / macOS / Termux:**
```bash
bash install.sh
```

**Windows:**
```bat
install.bat
```

### Manual Setup
```bash
pip install -r requirements.txt
cp config.example.json config.json
```

---

## 💻 Usage

Run the engine from CLI:
```bash
python scripts/engine.py "Luxury Matte Black Headphones" --materials "Aluminum & Leather" --accent "Gold"
```

Export a complete Markdown ad presentation deck:
```bash
python scripts/export_ad_suite.py "Luxury Matte Black Headphones" -o outputs/ad_campaign_deck.md
```

Extract visual schema from an image:
```bash
python scripts/vision_extractor.py path/to/image.jpg -o outputs/extracted_schema.json
```

---

## 📁 Repository Structure

```
image-to-json-ad-generator/
├── README.md
├── requirements.txt
├── install.sh
├── install.bat
├── config.example.json
├── scripts/
│   ├── engine.py
│   ├── vision_extractor.py
│   └── export_ad_suite.py
├── prompts/
│   ├── 01_system_prompt_vision_to_json.md
│   ├── 02_side_view_lateral_profile.md
│   ├── 03_four_angle_turnaround_grid.md
│   ├── 04_dynamic_hero_floating_shot.md
│   └── 05_top_down_knolling_flatlay.md
├── workflows/
│   ├── image_to_json_workflow.md
│   └── ad_creative_funnel_matrix.md
├── docs/
│   ├── ARCHITECTURE.md
│   └── ORIGINAL_REEL_METADATA.md
└── assets/
    └── sample_blueprint.json
```

---

## 📜 License

MIT License. Free for personal and commercial automation workflows.
