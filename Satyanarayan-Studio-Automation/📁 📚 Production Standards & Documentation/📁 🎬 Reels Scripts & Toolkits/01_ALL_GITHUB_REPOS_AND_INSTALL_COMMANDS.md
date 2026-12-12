# 🧰 ALL GITHUB REPOSITORIES, CLI COMMANDS & TOOLKITS

> ⚡ **Quick Reference**: Direct GitHub links, installation commands, and setup instructions extracted from all reels and workflows in this session. Zero fluff, 100% actionable.

---

## 📑 DIRECTORY OF REPOSITORIES & TOOLS

| # | Tool / Repo | Category | Primary Command / Link | Purpose |
|---|---|---|---|---|
| 1 | **Ponytail Agent Skills** | AI Coding Agent | `npx skills add dietrichgebert/ponytail` | Eliminates code bloat & cuts tokens by 50% |
| 2 | **GenOffice.ai** | Office Suite | [`github.com/genspark-ai/genoffice`](https://github.com/genspark-ai/genoffice) | Free 6-in-1 open-source MS Office alternative with MCP |
| 3 | **Instagram Agent Skill** | Social Automation | `instagram-agent-skill` | 13 local agents for script, niche, profile, hooks |
| 4 | **OpenCode CLI + Nemotron** | Open-Source AI | `curl -fsSL https://opencode.ai/install \| bash` | 1M+ token context coding agent with Nvidia NIM API |
| 5 | **Aident AI** | Workflow Automation | [`aident.ai`](https://aident.ai) | 1-prompt workflow builder with 1000+ app integrations |
| 6 | **Google Agent Builder & ADK** | Enterprise Agents | `pip install google-adk` | Google Cloud Vertex AI Agent Studio & Multi-Agent SDK |
| 7 | **WhatsApp Automation Bot** | Headless Media | Custom Webhook + n8n + YouTube Data API | Automated 35-45m documentary production pipeline |
| 8 | **Google AI Studio App Builder** | App Prototyping | [`aistudio.google.com/apps`](https://aistudio.google.com/apps) | Fast Android app prototyping + direct phone install via ADB |
| 9 | **Free AI PPT Builder** | Pitch Decks | [`gamma.app`](https://gamma.app) / [`napkin.ai`](https://napkin.ai) | Visual, graphic-driven interactive presentation maker |
| 10 | **Mac Battery Saver Setup** | macOS Automation | Shortcuts + BetterTouchTool ([`folivora.ai`](https://folivora.ai)) | Auto-disables Wi-Fi, BT, AirDrop on lid sleep |
| 11 | **Mac Accelerometer Taps** | macOS Hardware | Built-in Accelerometer Sensors | Chassis and table tap gestures for screenshot & app switch |
| 12 | **Windows Power-User Suite** | Windows OS | `cleanmgr`, `mrt`, `shell:AppsFolder` | Clean C-drive, built-in virus scan, reset display driver |
| 13 | **Aesthetic Windows Desktop** | Windows Customization | Lively Wallpaper + TranslucentTB | Live animated wallpapers + transparent taskbar |
| 14 | **New iPad Essential Stack** | iOS / iPadOS | Affinity Photo, Goodnotes, Procreate, Plex | Curated creative & entertainment apps |
| 15 | **Google Quick Share QR & LocalSend** | Cross-Platform Transfer | `quickshare.google` \| [`localsend/localsend`](https://github.com/localsend/localsend) | Zero-app instant Android ⇄ iPhone file & media transfer |

---

## 🛠️ 1. PONYTAIL AI CODING AGENT SKILL
* **GitHub**: [`https://github.com/dietrichgebert/ponytail`](https://github.com/dietrichgebert/ponytail)
* **What it does**: Clean code enforcer for Antigravity, Gemini CLI, Cursor, and Cline. Eliminates boilerplate code and saves ~50% context tokens.
* **Included Skills**: `ponytail`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`.
* **Install Command**:
  ```bash
  npx skills add dietrichgebert/ponytail
  ```
* **Steps**: Type `y` to proceed -> Select all skills -> Choose your agent (`Gemini CLI` / `Antigravity` / `Global`).

---

## 🏢 2. GENOFFICE.AI — 6-IN-1 OPEN-SOURCE OFFICE SUITE
* **Website**: [`https://genoffice.ai`](https://genoffice.ai)
* **GitHub**: [`https://github.com/genspark-ai/genoffice`](https://github.com/genspark-ai/genoffice) (Apache-2.0 License)
* **Downloads**: Windows (`.exe` ~156 MB), macOS (`.dmg`), Linux (`.AppImage` / `.deb`).
* **What it does**: Completely free, ad-free alternative to Microsoft 365 and Adobe Acrobat.
* **Built-in Workspace**:
  * Docs (`.docx` Word alternative)
  * Sheets (`.xlsx` Excel alternative)
  * Slides (`.pptx` PowerPoint alternative)
  * PDF Full Editor & Signer
  * Markdown & HTML live editor
  * Embedded AI agent + MCP (Model Context Protocol) server for terminal coding assistants.

---

## 📱 3. INSTAGRAM AGENT SKILL (13 LOCAL AGENTS)
* **GitHub Repository**: `instagram-agent-skill`
* **Features**: Runs 100% locally on PC ($0/month, zero paid API tools).
* **The 13 Agents**:
  1. Niche Research Agent
  2. Viral Hook Writer Agent
  3. Scriptwriting & Storyboard Agent
  4. Profile & Bio Optimizer
  5. Content Repurposing Agent
  6. Carousel Generator
  7. Caption & Hashtag Architect
  8. Competitor Deconstructor
  9. Trend Hunter
  10. Comment Reply Drafter
  11. Reel Pacing Auditor
  12. Posting Schedule Planner
  13. Engagement Velocity Booster

---

## 💻 4. OPENCODE CLI + NVIDIA NEMOTRON 3 ULTRA
* **Tool**: OpenCode CLI
* **Model**: Nvidia Nemotron 3 Ultra 550B (1M+ Token Context Window)
* **API Portal**: Get free API key from [Nvidia NIM (`build.nvidia.com`)](https://build.nvidia.com).
* **Install Command**:
  ```bash
  curl -fsSL https://opencode.ai/install | bash
  ```
* **Setup**: OpenCode CLI -> Paste Nvidia NIM API Key -> Select `Nemotron 3 Ultra 550B A55B`.

---

## ⚡ 5. AIDENT AI — 1-PROMPT WORKFLOW AUTOMATION
* **Website**: [`https://aident.ai`](https://aident.ai)
* **What it does**: Alternative to Zapier and Make driven entirely by single natural language prompts.
* **Integrations**: 1,000+ apps including Gmail, Google Sheets, Notion, Slack, Instagram, Twitter, LinkedIn.
* **Example Prompt**:
  ```text
  Build an automation to send me top latest startup and AI news to my gmail everyday at 9:55 PM IST.
  ```

---

## ☁️ 6. GOOGLE VERTEX AI AGENT BUILDER & ADK
* **Console**: [Google Cloud Agent Builder](https://cloud.google.com/products/agent-builder)
* **Agent Development Kit (ADK)**:
  ```bash
  pip install google-adk
  ```
* **Core Components**:
  * **Agent Studio**: No-code drag-and-drop prompt agent builder.
  * **Agent Garden**: Prebuilt production templates (Invoice processing, Deep Search, Data Science, Concierge).
  * **Model Armor**: Built-in enterprise security against jailbreaks and prompt injection.

---

## 🤖 7. HEADLESS YOUTUBE DOCUMENTARY AUTOMATION (WHATSAPP/TELEGRAM BOT)
* **Reference Channel**: **Empireon** (`@EmpireonHistory`) — 35-45 minute documentary channel.
* **Architecture Stack**:
  * **Trigger**: WhatsApp / Telegram Bot via Webhook
  * **Orchestrator**: n8n / Make / Python backend
  * **Script & Research**: Claude 3.5 Sonnet / Gemini 1.5 Pro
  * **Voiceover**: Cartesia TTS (`core/cartesia_tts.py`) / ElevenLabs
  * **Visuals**: Google Flow (`Nano Banana 2.1` / Imagen 3)
  * **Video Render**: FFmpeg / Remotion / CapCut automation
  * **Upload**: YouTube Data API v3 (auto-upload + thumbnail + SEO metadata)

---

## 🖥️ 8. WINDOWS POWER-USER SHORTCUTS & SYSTEM TOOLS

### A. Clean C Drive (`cleanmgr`)
* **Run Dialog**: Press `Win + R`, type `cleanmgr`, hit Enter.
* **Selection**: Select C: drive -> Check `Downloaded Program Files`, `Temporary Internet Files`, `DirectX Shader Cache`, `Delivery Optimization Files`, `Recycle Bin`, `Temporary Files`, `Thumbnails`.
* **Result**: Frees up 5-20 GB without touching personal documents.

### B. Microsoft Malicious Software Removal Tool (`mrt`)
* **Run Dialog**: Press `Win + R`, type `mrt`, hit Enter.
* **What it does**: Windows built-in deep hardware-level malware scan and cleaner.

### C. Show All Installed & Hidden Apps (`shell:AppsFolder`)
* **Run Dialog**: Press `Win + R`, type `shell:AppsFolder`, hit Enter.
* **What it does**: Opens hidden master app repository showing all desktop, UWP, and hidden store apps with instant uninstall capability.

### D. Restart Graphics Display Driver (`Win + Ctrl + Shift + B`)
* **Shortcut**: `Win + Ctrl + Shift + B`
* **What it does**: Screen blinks for 0.5s; instantly re-initializes the GPU display driver, fixing frozen apps and display glitching without rebooting.

---

## 🍏 9. MACBOOK & IPAD POWER-USER STACK

### A. Auto Battery Saver on Lid Close
* **Tools**: Apple Shortcuts App + BetterTouchTool ([`folivora.ai`](https://folivora.ai))
* **Shortcut 1 (`Mac Lid Off`)**: Turn off Wi-Fi, Turn off Bluetooth, Turn off AirDrop, Set Brightness to 15%.
* **Shortcut 2 (`Mac Lid On`)**: Turn on Wi-Fi, Bluetooth, AirDrop, restore display brightness.
* **BetterTouchTool Trigger**:
  * Event: `Before Mac Goes to Sleep` -> Action: `Run Shortcut: Mac Lid Off`
  * Event: `After Mac Wakes from Sleep` -> Action: `Run Shortcut: Mac Lid On`

### B. Body Tap & Table Knock Gestures
* **Sensors**: Internal accelerometer inside Apple Silicon MacBooks (M1/M2/M3/M4).
* **Gestures Configured**:
  * Single Tap on body: App switcher
  * Double Tap on body: Instant screenshot
  * Triple Tap on body: Close active window
  * Table Knock (fist on desk): Instant screen lock

### C. Essential iPad Apps Checklist
* **Office**: Pages, Numbers, Keynote (Free Apple Suite), Google Docs/Sheets.
* **Design & Photo**: Affinity Photo (Paid), Canva (Free).
* **Notes**: Goodnotes (Paid), Apple Notes (Free).
* **Video**: LumaFusion (Paid), VN Video Editor (Free), iMovie (Free).
* **Drawing & Animation**: Procreate (Paid), FlipaClip (Free).
* **Audio**: Lexis Audio Editor (Free).
* **Entertainment**: Plex (Free movies & TV).

---

## 📲 10. GOOGLE QUICK SHARE QR & CROSS-PLATFORM TRANSFER TOOLS

### A. Google Quick Share QR Relay
* **Official Web Relay**: [`quickshare.google`](https://quickshare.google) (Built into Android 10+ Quick Share)
* **What it does**: Direct cross-platform encrypted sharing between Android and iOS without installing apps on the iPhone.
* **Workflow**: Select file on Android -> Tap Share -> Tap Quick Share -> Tap "Share using QR code" -> Scan on iPhone camera -> Open `quickshare.google` in Safari -> Download file.

### B. LocalSend (Open-Source Multi-OS AirDrop)
* **GitHub**: [`https://github.com/localsend/localsend`](https://github.com/localsend/localsend) (50k+ ★)
* **Platforms**: Android, iOS, Windows, macOS, Linux.
* **Install via Package Managers**:
  ```bash
  # Windows
  winget install LocalSend.LocalSend

  # macOS
  brew install --cask localsend

  # Linux (Flathub)
  flatpak install flathub org.localsend.localsend_app
  ```

### C. NearDrop (Google Quick Share / Nearby Share for macOS)
* **GitHub**: [`https://github.com/grishka/NearDrop`](https://github.com/grishka/NearDrop)
* **What it does**: Allows macOS to receive files from Android devices via Quick Share over local Wi-Fi.

