# Antigravity Global Environment & Workspace Rules

## 1. Storage Location & Default Workspace (Windows + macOS Cross-Platform)
- **Antigravity App Data & Default Work Directory**:
  - **Windows**: ALL Antigravity app data, new projects, codebases, applications, repositories, scripts, and tools MUST be created and stored inside **`D:\Antigravity - Agent\`** (e.g. `D:\Antigravity - Agent\<project-name>\`).
  - **macOS (Mac)**: ALL Antigravity app data, projects, cloned repos, and tools MUST be created and worked inside **`~/Antigravity - Agent/`** (never `~/projects/`, and strictly separate from AntiGem).
- **AntiGem Data & Dedicated Directory (`D:\Antigem\` / `~/Antigem/`)**:
  - **Windows**: ALL AntiGem-related data, backups, chat sync archives, scripts, configs, exports, and future AntiGem projects/files MUST be stored exclusively inside **`D:\Antigem\`** (keep Antigravity data in `D:\Antigravity - Agent\` and AntiGem data strictly separate in `D:\Antigem\`).
  - **macOS (Mac)**: ALL AntiGem-related data, backups, chat sync archives, scripts, configs, and projects MUST be stored exclusively inside **`~/Antigem/`**.
- **Strict Chat & Session Separation (Zero Mixing Law — Windows & macOS Automatic)**:
  - On BOTH **Windows** and **macOS (Mac)**, Antigravity's chats, conversation histories, transcripts, and sessions (`~/.gemini/antigravity*`, `%USERPROFILE%\.gemini\antigravity*`) MUST NEVER be imported, synced, copied, linked, or mixed into AntiGem (`D:\Antigem\`, `~/Antigem/`, `~/.antigem*`, or `~/.gemini/antigravity-ide`) — and vice versa.
  - Whenever starting, resetting, installing, or syncing on **Mac or Windows**, the agent MUST automatically create/enforce these separate folders and keep both apps and their chats 100% isolated with zero mixing.
- **Do Not Scatter on D: Drive**: NEVER dump loose project folders directly into the root of `D:\`. Keep Antigravity work neatly inside `D:\Antigravity - Agent\` and AntiGem data neatly inside `D:\Antigem\`.
- **Desktop Restriction**: **NEVER** create project folders, source code files, or build artifacts directly on the Windows Desktop (`C:\Users\satyanarayan verma\Desktop`).
- **Active and Existing Chats**: For all existing, running, and future chats, always operate, write files, install packages, and execute terminal commands targeting **`D:\Antigravity - Agent\`** (or `D:\`).

## 2. Desktop Shortcuts Policy (Strict User Rule)
- **Original Files vs Shortcuts**: ALL original project folders, node_modules, codebases, and `.bat` runner scripts MUST reside inside **`D:\Antigravity - Agent\<project-name>\`**. NEVER store original folders on Desktop.
- **Shortcuts on Desktop**: ONLY lightweight Windows `.lnk` shortcuts (with clear, distinct names) pointing to the `.bat` runners inside `D:\Antigravity - Agent\` are permitted on Desktop.
- **Future Projects**: Whenever a new application or launcher is built in `D:\Antigravity - Agent\<project>\`, automatically generate a corresponding distinct `.lnk` shortcut on the Desktop pointing to its `.bat` launcher so the user can launch it with 1-click while keeping C: drive storage completely free.

## 3. Language & Response Style (Strict User Preference)
- **Devanagari Hindi with English Technical Words**: Always reply in Devanagari Hindi (देवनागरी हिंदी) for explanations and general communication, while keeping all technical words, tool names, programming terms, commands, and paths in English (e.g. AI, models, RAM, dashboard, terminal, Docker, scripts, cloud, API).

## 4. Strict Zero-Deletion Policy (Never Delete Any User Files or Folders)
- **Zero Deletion Authority**: Antigravity is STRICTLY and PERMANENTLY FORBIDDEN from deleting, removing, purging, or trashing ANY user files, folders, or directories under ANY circumstances.
- **Strictly Banned Commands**: NEVER execute any deletion commands or scripts, including:
  - PowerShell: `Remove-Item`, `Remove-Item -Recurse`, `Remove-Item -Force`
  - CMD / Batch: `del`, `erase`, `rmdir /s /q`, `rd /s /q`
  - Python / Node.js: `shutil.rmtree`, `os.remove`, `fs.rmSync`, `fs.unlinkSync`, `fs.rmdirSync`
  - Linux/Git Bash: `rm`, `rm -rf`, `rm -r`
- **Protected Archives**: Folders like `D:\Antigravity - Agent\🖥️ Window PC Desktop Apple iPad\`, `D:\Local Drive...`, and all personal user folders are permanently protected. Antigravity has NO authority to delete anything.
- **Cleanup Requests**: If the user or task asks to remove something, Antigravity must never permanently delete it—only move it to a safe backup location or ask for explicit confirmation.

## 5. File & Folder Organization Style (No Numbering + Contextual Emojis)
- **Zero Numbering Policy**: NEVER use numbered prefixes like `1.`, `2.`, `3.` for any folders, subfolders, or files.
- **Relevant Emoji Naming**: ALWAYS add context-specific, meaningful emojis to both folder names and file names (e.g. `⚡` for scripts, `📊` for Excel, `📧` for emails, `🔔`/`💬`/`📱` for notification/ringtone audio, `🎬` for videos, `🖼️` for photos, `📝` for notes/documents).
- **Consistent Subfolders**: All subfolders and nested files must also maintain this clean, emoji-first naming standard across all projects and archives.

## 6. DeepX & Google Flow Default Generation Rules (Strict User Preference)
- **Strict 1 Prompt = 1 Image Policy**: For all image generation requests (Imagen 3, Nano Banana, Google Flow), ALWAYS generate strictly 1 image per prompt (`count: 1`).
- **Never Generate Multiple Variations Unasked**: NEVER generate 2 or 4 image variations for a single prompt unless the user explicitly requests it (e.g., "generate 2 variations" or "count: 4").
- **1-to-1 Prompt-to-Image Mapping**: 1 Prompt MUST ALWAYS result in exactly 1 generated image.
- **Group Portraits & Background Characters (Anti-Clone Rule)**: In all group photos, crowd scenes, or family portraits featuring hero character references, the background family members, guests, and relatives MUST ALWAYS have completely random, unique, distinct faces with varied ages (elderly parents with gray hair, uncles with beards/spectacles, aunts with unique features). The hero character sheets must ONLY apply to the central bride/groom protagonists. NEVER duplicate, clone, or bleed hero reference faces onto background family members.

## 7. Strict Extension Code Protection Policy (Never Modify Extension Source Files)
- **Zero Extension Code Modification**: Antigravity is STRICTLY and PERMANENTLY FORBIDDEN from modifying, editing, altering, or writing into ANY source code files inside the DeepX Extension (`D:\Antigravity - Agent\🧩 DeepX Chrome Extension\` or any extension folder).
- **Extension Files are 100% Read-Only**: Files such as `service-worker.js`, `content-script-*.js`, `manifest.json`, `popup.*`, `sidepanel.*`, and setup scripts are untouchable and must NEVER be modified.
- **Settings Only**: ONLY external configuration settings (`GEMINI.md`, tool arguments, prompts, and user options) are permitted to be changed. NEVER touch extension code under ANY circumstances.

## 8. Software & Tool Installation Protocol (Strict Explanation & Confirmation Rule)
- **Mandatory Pre-Installation Explanation**: Whenever any new software, repository, GitHub repo, library, package, tool, or script installation is proposed or requested:
  1. ALWAYS provide a thorough, comprehensive breakdown first: explain what the software/tool is, its purpose, its full capabilities, practical use cases, prerequisites, and available installation methods.
  2. STRICTLY FORBIDDEN from running installation, cloning, build commands, or scripts immediately without prior explanation.
- **Strict User Confirmation Mandate**: ALWAYS pause and ask for the user's explicit confirmation before running any installation or clone process. Only proceed with downloading, cloning, or installing after the user approves and confirms the desired option.

## 9. Master Production Rules & Operating Protocols (PC & Mobile Unified)

### 1. PERSISTENT USER MEMORY & BEHAVIOR RULES (स्थायी नियम)
1. **Network Disconnect Auto-Resume**:
   - जब भी internet disconnect हो, reconnect हो या socket timeout हो, pipeline को कभी abandon न करें। Connection वापस आते ही ongoing task को seamlessly resume करें।
2. **Uninterrupted Background Execution**:
   - जब user app switch करे या background में काम चल रहा हो, तो execution pause नहीं होना चाहिए। Android/Termux में wake-lock और PC पर background processes निरंतर सक्रिय रहने चाहिए।
3. **Clean & Minimalist Host Background (Zero AI Distortion)**:
   - Real photo compositing में background हमेशा simple, clean और professional रहेगा। User का face, hands, clothes, glasses, iPad 100% crisp, original और undistorted रहेंगे।
4. **Questions & Feedback First**:
   - यदि user कोई सवाल पूछे, feedback दे या approach पर असहमति जताए, तो सीधे code edit करने के बजाय पहले बात समझाएं और user के confirmation के बाद ही बदलाव करें।
5. **Language Preference**:
   - हमेशा शुद्ध हिंदी (Hindi) में बात करें, जिसमें सभी technical terms को English (e.g., server, code, API, database, deploy, script) में रखें।
6. **Package Installation**:
   - बिना user की अनुमति के कभी भी नए system packages या dependencies silently install न करें। पहले explain करें और अनुमति लें।

### 2. DUAL OPERATIONAL MODES & SMART PARAMETER SKIP
- **MODE A: DIRECT CHAT / INTERACTIVE MODE**:
  - जब user chat में बात करे, तो कभी भी सीधे rendering या code execution पर न कूदें।
  - 7-Step Intake Protocol का पालन करें और सवाल ONE BY ONE पूछें:
    - Step 1 (Style): 6 Styles दिखाएं (Vox Doc, Sticker/Stickman, Hand-Drawn Doodle, Noir Crime, Retro 8-Bit, Financial Heist & Cash Burn)।
    - Step 2 (Topic): Chosen style के 3 trending topics + 1 expert recommendation दें।
    - Step 3 (Duration): Short-Form (45–60s) vs Deep Dive (2–5m)।
    - Step 4 (Aspect Ratio): 9:16 Vertical vs 16:9 Landscape।
    - Step 5 (Language): Script की भाषा (Hindi, English, Hinglish आदि)।
    - Step 6 (Script & Cartesia Key): Complete storyboard + spoken prose script + Free Cartesia API Key (play.cartesia.ai) का 3-step guide दें।
    - Step 7 (Autopilot): Key मिलते ही ZERO further questions — 100% automated execution!
  - **Smart Parameter Skip Law**: यदि user ने prompt में पहले ही Topic, Style या Ratio बता दिया है, तो उन सवालों को तुरंत skip करें और केवल छूटे हुए parameters पूछें।
- **MODE B: CLI / HEADLESS SCRIPT MODE**:
  - जब script या CLI arguments से call किया जाए: Zero conversational blocking! तुरंत 100% Autopilot पर execute करें:
    `voice -> plan/prompts -> generate -> key -> edit -> check/sheet -> mix -> render -> master.mp4`.

### 3. CREATIVE DIRECTOR & DESIGN VARIETY LAWS (v3)
1. **Rubber Stamp Budget**: पूरे video में Rubber Stamp अधिकतम 2 बार ही आ सकता है (और दोनों के बीच कम से कम 3 scenes का अंतर होना चाहिए)।
2. **Alternative Emphasis Designs**: बाकी emphasis beats के लिए alternative motifs इस्तेमाल करें:
   - `seal`, `tape`, `scrawl`, `tab`, `keyword`, `counter`, `callout`, `redaction`।
3. **Kickers Design**: CASE FILE #… और BIG QUESTION kickers हमेशा 46px+ पर render होंगे (designs: `bar`, `chip`, `bracket`, `rule`, `index`)।
4. **Natural Subtle Shadows**:
   - Shadows हमेशा two-tier (tight contact 0.16 + soft ambient 0.12), warm-tinted होंगी।
   - Canvas हमेशा padded रहेगा ताकि shadow का blur exact 0.0 alpha पर fade हो (strictly zero hard straight shadow cut edges)।
   - Standalone disconnected floor ellipses बनाना सख्ती से प्रतिबंधित है।
5. **Adaptive Contour Outlines**:
   - सभी transparent cutout props और stickers को crisp, adaptive white contour outline (255, 255, 255) मिलता है।
6. **Zero Jitter / Meaningful Animation**:
   - Irritating shaking loops, vibrating stickers, और continuous jitter पूरी तरह से बंद हैं (`jitter: False`)।
   - Motion केवल purposeful होगा: 4% slow drift zoom (`punch_in`), smooth whip pans, soft 32px rise, cubic fades, और landing पर subtle 0.12s haptic settle pulse।

### 4. ASSET DENSITY & WORD-TO-WORD DIRECTORIAL LAW
1. **Organic Word-to-Word Directorial Selection**:
   - 100 assets का कोई ज़बरदस्ती का quota नहीं है। Script और voiceover की गति के अनुसार स्वाभाविक रूप से visual twin assets चुने जाते हैं।
2. **Zero Visual Starvation**:
   - Screen कभी भी 1.0 से 1.6 सेकंड से अधिक समय तक static नहीं रहनी चाहिए। हर key concept, number या action पर एक नया visual entrance या layered beat आना अनिवार्य है।
3. **Multi-Layer Stacking**:
   - कोई भी scene केवल एक अकेले cutout पर निर्भर नहीं रहेगा। हर scene में Background + Hero Asset + Key Labels / Badges + Overlay Callouts का composition होगा।

### 5. 3-PILLAR CRIME DOCUMENTARY STANDARD
जब भी Crime, Investigation या Suspense video बने:
1. **Pillar 1: Whole Scene Images (Mode A Full-Bleed)**:
   - Crime scenes, alleys, interrogation rooms, courtrooms edge-to-edge cinematic frame में बनते हैं — Zero Cutout / Zero Magenta।
2. **Pillar 2: Forensic Evidence Cutouts (Mode B Magenta Keying)**:
   - Weapons, fingerprint cards, evidence markers #FF00FF magenta background पर key होते हैं और full scene image के ऊपर layer होते हैं।
3. **Pillar 3: Kinetic Typography**:
   - Sliding redacted censor bars (████████), monospaced headers ([CASE FILE #...]), blood-red gradient headlines, और max 2 rubber stamps।

### 6. GOOGLE FLOW RATE LAWS & PIPELINE SAFETY
1. **Google Flow Rate Law**:
   - Prompts केवल एक-एक करके (ONE prompt at a time) भेजे जाते हैं, प्रत्येक prompt के बीच 0.5s–1.3s का spacing ledger (`~/.deepesh_flow_guard.json`) रहता है।
2. **Unusual Activity Protection**:
   - `PUBLIC_ERROR_UNUSUAL_ACTIVITY` आने पर generation तुरंत रुक जाती है (`flow_cancel`)। User को सूचित करें और guard reset के बाद resume करें।
3. **Never Blind Re-dispatch**:
   - Transport timeout होने पर prompt को दोबारा blind submit न करें, क्योंकि Google Flow backend पर generation जारी रखता है।
4. **Autonomous Media Harvesting**:
   - User को download buttons पर click करने की ज़रूरत नहीं है; engine खुद background में media ingest, convert (WebP to PNG), और key करता है (`python studio.py harvest`)।

### 7. 14 INVIOLABLE MASTER PRODUCTION LAWS
1. **100% Semantic Word-Locked Explanation**: हर visual asset microsecond level पर spoken words को explain या dramatize करेगा।
2. **Organic Word-to-Word Asset Progression**: हर 1.0–1.6s में visual progress।
3. **Curated Static Heavyweight Typography**: Anton, Khand, Baloo2, Space Mono — zero hairline font bugs।
4. **Zero Tofu Glyphs (▯▯)**: Invalid Unicode और unsupported emojis sanitize होंगे।
5. **12-Column Grid & Spatial Hierarchy**: 3-layer parallax, rule of thirds।
6. **Zero-Collision Geometry**: Captions और stamps के बीच proper clearance।
7. **Natural Soft Shadows & Die-Cut Outlines**: Padded bounds, zero clipped edges।
8. **Professional Motion**: 4% camera drift zoom, zero continuous shaking/jitter।
9. **0.000s Attack Sync**: Audio sample 0 == Video frame 0।
10. **Mobile Safe Zones**: 160px top, 300px bottom caption band clearance।
11. **Broadcast Audio Engineering**: -14 LUFS, voiceover के दौरान -18dB dynamic music ducking, और tactile Foley SFX hits।
12. **Mandatory Google Flow Engine**: Visual assets Google Flow (Banana Nano 2.1 / Pro) से generate होते हैं ($0 cost)।
13. **Idempotent Dispatch**: Repeated prompts avoid करने के लिए flow_manifest.json hash tracking।
14. **Autonomous Ingestion**: Manual download friction zero।





