---
name: instant-link-to-video-autopilot-engine
description: Super-fast autonomous link ingestion and video/ad production engine. Takes any pasted URL (Google Drive folder, Google Docs, Instagram Reel, YouTube video, TikTok, or direct media) and instantly ingests content, transcribes spoken dialogue, extracts AI prompts, creates a Google Flow project, generates 9:16/16:9 visual master assets via Nano Banana 2.1 ($0 credits), and outputs ready-to-render production pipelines on 100% autopilot.
version: 1.0.0
type: user_created_manual_skill
removable: true
author: Satyanarayan Studio
created_at: 2026-11-08T23:22:00+00:00
---

# 🚀 39. Instant Link-to-Video Autopilot Engine

> **Universal Execution Law**: Whenever the user sends ANY link (Google Drive, Google Docs, Instagram Reel, YouTube video, or cloud storage) with or without brief instructions, the engine executes with **ZERO questions and super-fast speed**.

---

## ⚡ The 4-Step Instant Execution Loop

```mermaid
flowchart LR
    A["User Pastes Link\n(Drive / Doc / Video / Social)"] --> B["1. Autonomous Ingestion\n(Fast Curl / Metadata / Audio)"]
    B --> C["2. Prompt & Script Extraction\n(Verbatim VO + Image/Video Prompts)"]
    C --> D["3. Google Flow Execution\n(Project Setup + Nano Banana 2.1 9:16)"]
    D --> E["4. Instant Visual Delivery\n(Embedded Image + 1-Click Code)"]
```

---

## 🛠️ Step 1: Link Ingestion Strategy
1. **Google Drive Folder / File**:
   - Extract public folder ID or file ID.
   - Read embedded documents (export as `.txt`).
   - Download video/audio if transcription or frame inspection is needed.
2. **Google Docs**:
   - Fetch via `https://docs.google.com/document/d/<ID>/export?format=txt`.
   - Parse image generation prompts, video prompts, and negative prompts.
3. **Instagram / YouTube / Social URLs**:
   - Extract title, audio transcript, on-screen text overlays, and hook formulas.

---

## 🎨 Step 2: Instant Google Flow Generation
1. Check `deepx_status` (Google Flow bridge).
2. Create/Open the dedicated project via `flow_create_project`.
3. Dispatch the visual prompt via `flow_generate_image` (Nano Banana 2.1, 9:16 or 16:9, $0 credits).
4. Save the generated asset to the conversation artifact directory and embed it immediately in chat.

---

## 📦 Step 3: Turnkey Output Standard
Always output:
1. **Verbatim Spoken Script** (Hinglish + Hindi).
2. **Master Prompts** (Image prompt + Google Flow video prompt).
3. **Embedded Visual Asset** (Live preview rendered in Google Flow).
4. **Immediate Next Step Action**.
