# 👤 Gemini Strict Facial Consistency Mode & Identity Lock Master Engine

> 📱 **Source**: Instagram Reel by `@vidit.creates` (`DbisCEYxEFS`)
> 🎯 **Core Goal**: Maintain 100% subject identity and eliminate "face drift" in AI image generations (Google Gemini, Google Flow Nano Banana 2.1, Imagen 3, Midjourney, ChatGPT).

---

## 📋 The Master Instruction Prompt (1-Click Copy)

```text
Enable strict facial consistency mode, prioritize the facial feature from the provided reference image for all the subsequent generation, maintain the subject’s identity accurately while only adapting the pose, lighting, and surrounding. Do not alter their facial structure.
```

---

## ⚙️ How It Works (The Cognitive Mechanism)

AI diffusion and transformer image models naturally suffer from **"Face Drift"** — whenever you ask for a different angle, lighting, or outfit, the model re-interprets facial landmarks (jawline, distance between eyes, nose contour, lip fullness).

By invoking **"Enable strict facial consistency mode"** as an imperative instruction:
1. **Facial Feature Prioritization**: Tells the model's visual cross-attention layers to anchor rigidly to the reference portrait's embedding.
2. **Selective Adaptation**: Expressly isolates degrees of freedom to **pose, lighting, and surroundings** only.
3. **Negative Constraint**: *"Do not alter their facial structure"* enforces strict boundary checking on cheekbones, nose bridge, eye shape, and jawline geometry.

---

## 📲 How to Setup in Google Gemini (App & Web)

### Option 1: Gemini Personal Assistance / Custom Instructions (Permanent)
1. Open [**gemini.google.com**](https://gemini.google.com) or the **Google Gemini Mobile App**.
2. Tap on your **Profile Picture (Top Right)** → **Settings**.
3. Select **"Your info & preferences"** / **"Personal intelligence"** / **"Custom Instructions"** (or create a dedicated **Gem** titled *"Consistent Portrait Creator"*).
4. Paste the Instruction Prompt in the system instructions box.
5. Save. Now Gemini remembers this rule across all chats!

### Option 2: Per-Chat Usage (Instant 1-Click)
1. In any new Gemini chat, paste the prompt along with your reference selfie/photo.
2. Example Prompt:
   ```text
   Enable strict facial consistency mode, prioritize the facial feature from the provided reference image for all the subsequent generation, maintain the subject’s identity accurately while only adapting the pose, lighting, and surrounding. Do not alter their facial structure.

   Please generate: A high-fashion magazine cover shot of this person standing on a rooftop in Tokyo at dusk, neon rain reflections, 35mm film photography, cinematic shallow depth of field.
   ```

---

## 🎬 Integration with Satyanarayan Mobile Studio & Google Flow

This rule is permanently active in `GEMINI.md` and `AGENTS.md`:
- Whenever generating character assets via Google Flow (`🍌 Nano Banana 2.1` / `Imagen 3`), this instruction is automatically applied to `ELEMENTS.tsv` and `SHOTS.json` for character-centric shots.
