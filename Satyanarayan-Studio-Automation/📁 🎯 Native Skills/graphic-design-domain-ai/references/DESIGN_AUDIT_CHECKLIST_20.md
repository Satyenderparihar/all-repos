# 📋 The 20-Point Design Audit Checklist & QA Quality Gates
> **Source**: Chapter 16, *Graphic Designing: Complete Domain Knowledge + AI* (Satyanarayan AI Research Centre / Amandeep Ravish)
> **Directorial Mandate**: Never say "achha nahi lag raha". Convert subjective feelings into concrete checklist numbers. Score every design before shipping.

---

## 🔍 1. The Master 20-Point Design Audit Checklist

Every generated thumbnail, poster, scene layout, or creative must be audited against these 20 objective criteria.

| # | Inspection Question | Target Standard | Pass/Fail |
|---|---|---|---|
| **1** | **Primary Focal Point**: Did the eye land immediately on the intended hero (Headline or Product)? | First 500ms fixation is on the main element | [ ] |
| **2** | **3-Second Comprehension**: Can a stranger understand the core value proposition within 3 seconds? | Zero cognitive friction; instant message clarity | [ ] |
| **3** | **Contrast Ratio**: Does body text meet 4.5:1 and display headlines meet 3.0:1 contrast against backdrop? | Dark text on light, or light text on dark | [ ] |
| **4** | **Mobile Thumb-Size Legibility**: Is the headline instantly legible when scaled down to a tiny phone screen? | 140px+ thumbnail text; 72px+ mobile social post | [ ] |
| **5** | **Font Discipline**: Are there strictly 2 (at most 3) distinct typeface families utilized? | 1 Display Headline + 1 Clean Body Sans | [ ] |
| **6** | **Typographic Mood Alignment**: Does the font emotion match the client industry (e.g. no script in banking)? | Professional fonts for corporate; heavy bold for gym | [ ] |
| **7** | **3-Tier Hierarchy**: Are the 3 visual levels unmistakable (Level 1: 3x, Level 2: 1.5x, Level 3: 1x)? | Big is truly big, small is cleanly small | [ ] |
| **8** | **Strict Alignment**: Does every single visual element snap to an invisible vertical/horizontal grid? | Common left margin; zero accidental misalignments | [ ] |
| **9** | **Proximity Grouping**: Are related elements grouped tightly together and separated from unrelated blocks? | Headline + Subtitle close; CTA distinct | [ ] |
| **10**| **Margins & Safe Zones**: Are all critical elements kept within safe boundaries (15% padding from borders)?| Instagram icons and YouTube timecodes don't cover text | [ ] |
| **11**| **60-30-10 Color Discipline**: Is the composition strictly governed by the 60% dominant, 30% secondary, 10% accent rule? | At most 3 core colors; zero chaotic color spam | [ ] |
| **12**| **Color Psychology Alignment**: Does the color palette respect industry emotional norms (e.g. teal for health)? | Red/Yellow for food; Navy for coaching/banks | [ ] |
| **13**| **Imagery & Brand Consistency**: Does the photographic/illustration style match the brand tier? | No flat cartoon icons mixed with luxury serif | [ ] |
| **14**| **Zero AI Artifacts**: Is the asset 100% free of warped fingers, mangled text, floating debris, and watermarks? | Pristine anatomical integrity and clean edges | [ ] |
| **15**| **Generous Negative Space**: Does the canvas breathe with at least 30% empty space, or is it crammed to borders? | Breathing room elevates perceived luxury and focus | [ ] |
| **16**| **Single Unambiguous CTA**: Is there exactly one primary action button (e.g. 'Call Now', 'Book Slot')? | Never confuse the viewer with competing CTAs | [ ] |
| **17**| **Logo Sizing & Placement**: Is the logo placed in a corner with breathing room, sized elegantly (10-15% width)? | The logo supports the message; it doesn't dominate | [ ] |
| **18**| **Hindi Typography & Matra Integrity**: Are upper matras, lower matras, conjuncts, and English numerals intact? | Shirorekha unbroken; zero underline cutting matras | [ ] |
| **19**| **Platform Resolution & Ratio**: Are pixel dimensions and aspect ratios 100% compliant with the channel? | 16:9 for YouTube, 9:16 for Reels, 4:5 for Feed | [ ] |
| **20**| **Brand Repetition**: Does this creative look like a sibling of the client's previous successful posts? | Consistent font weights, hex codes, and borders | [ ] |

---

## 🚦 2. The Quality Score Gating Rules

* **16 to 20 YES Scores**: **APPROVED FOR PRODUCTION / RENDERING**. Ship immediately with high confidence.
* **12 to 15 YES Scores**: **SURGICAL REVISION REQUIRED**. Do not scrap the design; fix only the specific failing points (e.g. increase contrast or reduce font count).
* **Under 12 YES Scores**: **REJECTED**. The fundamental architecture is broken. Redo from scratch with the 8-Part Universal Prompt.

---

## ⚠️ 3. The 8 Most Common Design Disasters & 1-Step Cures

1. **Disaster 1: "Everything is Big" (Zero Hierarchy)**:
   - *Problem*: When headline, sub-line, phone number, and badge are all large, the eye has nowhere to land.
   - *Cure*: Make the primary headline **3x larger** than everything else. Reduce all secondary text to half size.
2. **Disaster 2: Low Contrast (White Text on Yellow / Light Backgrounds)**:
   - *Problem*: White or light text over yellow, orange, or light photography becomes invisible on mobile screens.
   - *Cure*: Darken the text to deep navy (`#1E3A8A`) or charcoal (`#1F2937`), or place a solid dark pill behind the text.
3. **Disaster 3: Font & Color Clutter**:
   - *Problem*: 5 fonts and 6 rainbow colors crammed into a single 1080x1080 image.
   - *Cure*: Restrict to **strictly 2 fonts** (1 Display + 1 Body Sans) and **3 colors** (60-30-10 rule).
4. **Disaster 4: Missing Margins (Edge Cramming)**:
   - *Problem*: Text touches the absolute screen borders and gets cropped by mobile app interfaces.
   - *Cure*: Establish a mandatory **15% interior margin** on all four sides.
5. **Disaster 5: Generic Fake AI Faces**:
   - *Problem*: Glossy, porcelain-skin stock models that scream "fake bot".
   - *Cure*: Prompt for `"candid 35mm photography, natural skin pores, realistic Indian expressions, natural ambient lighting"`.
6. **Disaster 6: Giant Oversized Logos**:
   - *Problem*: Client demands a massive logo in the center that eats the entire composition.
   - *Cure*: Position the logo in the top-left or top-right corner at a tasteful **10% to 15% width**.
7. **Disaster 7: Broken Alignment**:
   - *Problem*: Headlines centered, body text left-aligned, buttons shifted right.
   - *Cure*: Snap all typographic elements to a single unified **Left Margin Grid**.
8. **Disaster 8: AI Hallucinations & Clutter**:
   - *Problem*: Floating random shapes, pseudo-text scribbles, extra hands.
   - *Cure*: Add negative constraints: `"clean empty space, no text, no letters, no extra hands, no watermark, print-quality"`.

---

## ⚡ 4. Rapid AI Variation Selection: The 6-Point Filter

When Google Flow (`Nano Banana 2.1` / `Imagen 3`) generates 4 image variants, do NOT waste time auditing all 20 points. Run this **6-Point Rapid Filter**:

1. **Point 1**: Did the eye land on the subject immediately?
2. **Point 3**: Is there enough contrast to overlay readable typography?
3. **Point 7**: Is the size scale and focal weight balanced?
4. **Point 13**: Does the visual style match the required brand tone?
5. **Point 14**: Is the image 100% free of deformed anatomy or floating junk?
6. **Point 15**: Is there clean negative space to place headlines?

*Select the variant that scores highest across these 6 points. Clean up minor details in post-processing!*
