# 🇮🇳 Master Hindi & Devanagari Typography Guide
> **Source**: Chapter 17, *Graphic Designing: Complete Domain Knowledge + AI* (Satyanarayan AI Research Centre / Amandeep Ravish)
> **Market Reality**: Over 70% of Indian local ads, hoardings, YouTube thumbnails, Instagram reels, and WhatsApp business creatives run in Hindi / Devanagari.

---

## 🏛️ 1. Devanagari Script Anatomy: The Designer's Perspective

Devanagari is fundamentally different from Latin (English) typography. It possesses a continuous structural top line (**Shirorekha**), multi-tier vertical vowel extensions (**Matraas**), and complex consonant conjuncts (**Samyuktaksar**).

```
   [ Upper Matra Zone ]      ै   ी   ं   ौ        <-- 1.7x - 1.9x line-height needed!
  ==========================================       <-- SHIROREKHA (Headline Bar)
   [ Main Body Zone ]         भ   ा   र   त
  ==========================================       <-- Baseline
   [ Lower Matra Zone ]       ु   ू   ृ            <-- NEVER UNDERLINE HINDI TEXT!
```

### The 6 Structural Rules:

1. **शिरोरेखा (Shirorekha / Headline Bar)**:
   - The horizontal bar that links characters into a single unified word-block.
   - ⚠️ **Tracking / Letter-spacing Law**: Setting positive letter-spacing (`tracking > 0`) tears the shirorekha apart into broken, amateurish fragments. Always keep tracking at `0` for body text, and between `-1%` and `+2%` for display headlines.
2. **ऊपर की मात्राएँ (Upper Vowel Marks - ि, ी, ं, ै, ौ, ँ)**:
   - Extend high above the shirorekha.
   - Standard English line-height (1.4x–1.5x) causes upper matras to collide with the line above. Devanagari requires a **line-height of 1.7x to 1.9x** for paragraphs, and generous top padding inside highlight boxes.
3. **नीचे की मात्राएँ (Lower Vowel Marks - ु, ू, ृ)**:
   - Extend below the character baseline.
   - 🚫 **Underlining is Completely Forbidden**: Placing an underline below Hindi text slices directly through lower matras (जैसे 'कु', 'रू', 'कृ'). Never use `text-decoration: underline`. Use **Highlight Boxes (Yellow/Red pills)** or contrasting text colors instead.
4. **संयुक्ताक्षर (Consonant Conjuncts - क्ष, त्र, ज्ञ, द्ध, क्त, स्त)**:
   - Two consonants fused into a single ligature glyph.
   - Poorly developed or non-standard fonts break conjuncts into missing rectangles (`▯`) or fragmented stems. Always test a prospective font with: `"क्ष त्र ज्ञ द्ध क्त स्त ॐ"` at your target weight before committing.
5. **अनुस्वार और चंद्रबिंदु (Anusvara & Chandrabindu - ं, ँ)**:
   - Delicate dots that vanish on low-resolution mobile screens if the font size is too small. Maintain at least **72px height on mobile social posts** and **120px–200px on YouTube thumbnails**.
6. **नुक़्ता (Nukta - क़, ख़, ज़, फ़, ड़, ढ़)**:
   - A lower dot required for correct pronunciation of Urdu-origin words common in Bollywood, poetry, and North Indian dialogue. Verify that the font supports Unicode Nukta glyphs.

---

## 🔠 2. Hindi Font Categories & Applications

All recommended fonts are Google Fonts (Free, Unicode compliant, full commercial licensing).

### A. Bold Display / High-CTR Thumbnails
*Super-condensed, ultra-heavyweight, fits long Hindi words in limited space.*
- **Teko** (Weights: 400, 500, 600, 700) — The undisputed king of Hindi thumbnails and YouTube titles.
- **Khand** (Weights: 400, 500, 600, 700) — Sharp, aggressive, architectural angles. Best for Crime, Thriller, and Mystery.
- **Rajdhani** (Weights: 500, 600, 700) — Square technical curves, tech breakdowns, financial fraud stories.
- **Baloo 2** (Weights: 600, 700, 800) — Extra-bold rounded curves, playful, vibrant, educational explainers.
- **Yatra One** (Weight: 400) — Hand-painted Mumbai local transport signboards, festive, cultural.
- **Bakbak One** (Weight: 400) — Chunky cartoon impact display, kids entertainment.
- **Gajraj One** (Weight: 400) — Immense elephantine weight, massive discount hoardings.

### B. Modern Sans / Social Media & Corporate
*Clean, balanced, contemporary corporate clarity.*
- **Poppins Devanagari** (Weights: 400 to 900) — India's #1 corporate and startup font; 100% optical match with Latin Poppins.
- **Mukta** (Weights: 400, 600, 700) — Modern grotesque sans with crisp terminals; coaching and healthcare.
- **Hind** (Weights: 400, 500, 600, 700) — Highly legible body text font, brochures and app UI.
- **Noto Sans Devanagari** (Weights: 400 to 900) — Google's universal fallback; bulletproof Unicode glyph coverage.
- **Palanquin Dark** (Weights: 500, 600, 700) — Contemporary sans with gentle calligraphic contrast.

### C. Traditional Serif & Literary Heritage
*Book publication, wedding invitations, luxury, cultural events.*
- **Tiro Devanagari Hindi** (Weights: 400, Italic) — Traditional press publishing serif, royal invitations.
- **Martel** (Weights: 700, 800, 900) — Heavy book serif with prominent horizontal serifs, editorial essays.
- **Rozha One** (Weight: 400) — High-contrast Didone fashion serif; royal jewellery, high-society Diwali cards.
- **Eczar** (Weights: 600, 700, 800) — Contemporary calligraphic serif with expressive terminals.
- **Sahitya** (Weights: 400, 700) — Classic Indian literature typeface, poetry anthologies.

### D. Handwritten & Personal Touch
- **Kalam** (Weights: 300, 400, 700) — Natural ballpoint / felt-tip pen handwriting; personal notes, quotes, cafe menus.
- **Amita** (Weights: 400, 700) — Flowing casual brush script, festive greetings.
- **Tillana** (Weights: 500, 700) — Decorative calligraphic Indian dance script.

---

## 🤝 3. Hindi + English Bilingual Typography: 10 Master Pairings

When creating mixed bilingual creatives (common across 90% of Indian brands), pair fonts that share the same visual weight, curvature, and structural DNA.

> ⚖️ **The Optical Sizing Ratio**: Because of the Shirorekha and upper matras, Hindi characters appear **5% to 10% larger** than English characters at the exact same point/pixel size. Always scale down Hindi text by **5% to 10%** relative to the English font so their optical visual weights balance cleanly!

| # | Hindi Font | English Font | Vibe & Design Mood | Ideal Industry / Use Case |
|---|---|---|---|---|
| **1** | **Teko Bold** | **Bebas Neue** or **Anton** | High energy, compressed, loud | YouTube Thumbnails, Flash Sale posts |
| **2** | **Khand Bold** | **Oswald** | Sharp, athletic, urgent | Gyms, Crime documentaries, Sports events |
| **3** | **Poppins Devanagari** | **Poppins Bold** | Clean, modern, trustworthy | Startups, EdTech, SaaS apps, Instagram |
| **4** | **Mukta Bold** | **Montserrat** | Friendly corporate, polished | Coaching institutes, Clinics, B2B services |
| **5** | **Hind Regular** | **Inter** or **Roboto** | Neutral, invisible, readable | Body text, Legal disclaimers, Brochures |
| **6** | **Baloo 2 ExtraBold**| **Fredoka** or **Nunito** | Warm, bouncy, sweet | Bakeries, Kids preschool, Food delivery |
| **7** | **Tiro Devanagari** | **Playfair Display** | Heritage luxury, regal | Weddings, Gold jewellery, Premium ethnic |
| **8** | **Martel Bold** | **Merriweather** or **Lora** | Intellectual, authoritative | Book covers, Editorial analysis, Blogs |
| **9** | **Yatra One** | **Cinzel** | Ancient, cultural, celebratory| Navratri, Diwali, Temple trusts, Heritage |
| **10**| **Kalam Bold** | **Caveat** or **Pacifico** | Personal, heartfelt, informal | Personal branding, Cafe chalkboards, Quotes |

---

## 📏 4. Spacing, Sizing & Alignment Specifications

| Parameter | Body Text Rules | Headline / Thumbnail Rules |
|---|---|---|
| **Line-Height (Leading)** | **1.7x to 1.9x** (English uses 1.4–1.5x) | **1.1x to 1.2x** (Check matra clearance!) |
| **Letter-Spacing (Tracking)** | Strictly **0** (Shirorekha breaks otherwise) | **-1% to +2%** maximum |
| **Minimum Size (Mobile)** | **16px** (Never go lower on phones) | **72px+** (Instagram), **140px–220px** (Thumbnails) |
| **Minimum Size (Print)** | **10pt to 11pt** (Flyers, brochures) | **36pt to 60pt+** (Posters, hoardings) |
| **Alignment** | **Left-aligned** (Best readability) | **Left** or **Center**; **NEVER Justify**! |
| **Emphasis Treatment** | Bold weight or contrasting color | **Highlight Box** or **Contrasting Stroke** |

*Why Justification Fails in Hindi: Justify alignment forces artificial whitespace between words. Because Hindi words have unbroken shirorekhas, the gaps between words appear massive, uneven, and visually broken.*

---

## 🎯 5. The 6 Master Rules for Hindi YouTube Thumbnails & Posters

1. **3 to 5 Spoken Words Maximum**:
   - Hindi words have more syllables and physical width than English (`"Without touching"` = 15 chars; `"बिना हाथ लगाए"` = 14 chars + complex matras).
   - Exceeding 5 words forces font downsizing, reducing mobile click-through rates.
2. **The Highlight Box Technique (पीला/लाल बॉक्स)**:
   - Place dark text over a vivid Canary Yellow (`#FFEF00`) or Gold (`#D4AF37`) box, or white text over Crimson (`#DC143C`).
   - Add extra vertical padding inside the box (at least 20% font height on top and bottom) so upper matras (ै, ी) and lower matras (ु, ू) never touch the box borders.
3. **Adaptive 2px–5px Dark Stroke / Outline**:
   - Place a bold dark outline (`#0A0A0A`) around white or yellow Hindi text to ensure readability when superimposed over faces or photographic scenes.
   - Ensure font weight is bold enough so inner loops in letters like 'क', 'म', 'न' do not clog with stroke color.
4. **Standardize on English Numerals (50%, ₹499, 2027)**:
   - Modern Indian audiences process English digits (`0-9`) 3x faster than Devanagari numerals (`०-९`).
   - Always render discounts, prices, years, and statistics using Latin digits (`"₹499"`, `"50% छूट"`, `"2027 का सच"`).
5. **Mixed-Line Bilingual Precision**:
   - In lines like `"AI से Video बनाओ"`, render English words (`AI`, `Video`) using the exact matching Latin font family or equivalent weight so baseline and stroke thickness match seamlessly.
6. **Zero Matra Clipping on Drop Shadows**:
   - When adding drop shadows or 3D extrusions, ensure shadow offset is strictly downward-right and blur radius is padded to prevent overlapping lower vowel glyphs.

---

## 🤖 6. AI Generation vs. Post-Processing Mandate (Universal Law)

> 🚨 **CRITICAL AGENT LAW**: AI image models (Nano Banana, Imagen 3, Midjourney, DALL-E) **cannot reliably generate complex Devanagari matras, conjuncts, and shirorekhas**. AI models hallucinate distorted squiggles and unreadable pseudo-Sanskrit glyphs.

### The Professional Production Pipeline:
1. **AI Image Generation (Step 1)**:
   - Generate the background scene, environmental lighting, photographic models, and props using Google Flow AI (`Nano Banana 2.1` / `Imagen 3`) with **clean negative space** (e.g. `"left third plain solid navy background for text, right third showing Indian character"`).
   - Use negative constraints: `"no text, no letters, no typography, clean background"`.
2. **Typographic Post-Processing (Step 2)**:
   - Overlay authentic Devanagari text in post-processing using Satyanarayan Mobile Studio's vector rendering engines (`core/canvas_ops.py`, `studio.py`, Pillow, or ASS subtitle renderers) using true TTF/OTF fonts (`Teko-Bold.ttf`, `Khand-Bold.ttf`, `Poppins-Bold.ttf`).
   - This guarantees 100% razor-sharp, zero-tofu (`▯`), perfectly rendered Devanagari typography every single time.
