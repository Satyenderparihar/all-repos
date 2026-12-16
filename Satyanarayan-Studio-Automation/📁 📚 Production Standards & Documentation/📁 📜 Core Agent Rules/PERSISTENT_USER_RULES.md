# PERSISTENT USER RULES & MEMORY (PERMANENT)

## 1. Network Disconnect & Reconnect Auto-Resume
- Whenever the network/internet disconnects or reconnects, or a socket times out, the agent must NEVER give up or require manual re-triggering.
- Automatically catch network dropouts, wait for reconnection, and seamlessly resume the ongoing pipeline from where it left off.

## 2. Uninterrupted Background, Multi-Chat & Recents-Swipe Immunity (The Inviolable Daemon Law)
- **App-Swipe / Recents-Removal Immunity**: Even if the user removes or swipes away the Antigravity app or Termux from the Recent Apps running list, the tasks/processes (video rendering, image generation, audio mixing, Python scripts) MUST NOT terminate or pause. They run as detached system daemons with SIGHUP immunity and `termux-wake-lock`.
- **Manual Stop Exclusivity**: Ongoing processes will ONLY and EXCLUSIVELY stop or pause if the user manually and explicitly requests to stop, pause, or kill the process from inside the chat. No external event (closing the app, swiping away, locking screen, network drop) will ever stop the tasks.
- **Multi-Chat Concurrency**: When switching between chats or running 10+ chats simultaneously, every chat's background tasks continue running continuously and independently.
- **State Auto-Sync on Reopen**: When the user reopens the app or switches back to the chat, the agent immediately inspects disk manifests (`progress.json`, `flow_manifest.json`, `VO.tsv`, logs) and reports the live progress or completion.

## 3. Clean & Minimalist Host Background (Zero AI Distortion)
- When placing the user's real photo into a studio or replacing backgrounds:
  - Keep the background SIMPLE, NEAT, and CLEAN (e.g. solid/textured dark charcoal wall with a subtle soft warm vignette glow).
  - NEVER overcrowd the background with chaotic extra objects, random gadgets, or clutter.
  - The user's original face, hands, clothes, glasses, iPad, and accessories must remain 100% intact, crisp, and authentic with ZERO AI hallucinations, vanishing parts, or distortion.

## 4. Manual Skills Tracking, Isolation & Safe Removal Protocol (Permanent Memory)
- **Separate Registry & Tracking**: All manually created or user-requested skills MUST be tracked in `~/.gemini/config/manual_skills_registry.json` and mirrored in `~/.gemini/config/manual_skills_archive/`.
- **System vs Manual Skills Distinction**: Built-in/system skills are permanently protected and never touched. Only user-created manual skills can be edited, archived, or deleted.
- **On-Demand Safe Removal**: When the user asks to remove, delete, or clean up any manual skill (e.g. "remove this skill", "manual skill hata do", "delete insta-reels"):
  - Locate the skill in `manual_skills_registry.json`.
  - Safely archive/remove it from active directory `~/.gemini/config/skills/<name>`.
  - Update the registry status to `removed` / `archived`.
  - Confirm the removal to the user in clean Hindi.

## 5. Strict Project Isolation & "1 Video = 1 Master Folder" Architecture Law (Permanent Memory)
- **Zero Common Dumping Grounds Mandate**:
  - NEVER create, re-create, or use common dumping folders like `01_Exported_Videos/` or dump multiple videos and thumbnails together.
  - NEVER dump `.mp4` video files and `.jpg` / `.png` thumbnail files in the same folder.
- **The "1 Video = 1 Master Folder" Strict Law**:
  - Every single video produced or exported MUST have its own dedicated, isolated master folder under `/storage/emulated/0/Satyanarayan_Studio/<Video_Name>/` (e.g. `01_Overthinking_30s_Rule/`, `02_Placebo_Money/`, etc.).
  - Inside that video's master folder, everything MUST be strictly categorized into these 5 dedicated subfolders:
    1. 📁 `01_Video/`: Contains ONLY the final master video (`.mp4`) for that project. Zero images.
    2. 📁 `02_Thumbnails/`: Contains ONLY the thumbnails (YouTube 16:9 Master, Instagram Reels / Shorts 9:16 Cover, mobile feed simulation previews, and raw AI generation base files).
    3. 📁 `03_Audio/`: Contains ONLY audio assets (`Voiceover.wav`, `Full_Mix.wav` -14 LUFS, and `cues.tsv`).
    4. 📁 `04_Assets/`: Contains ONLY visual assets (`03_Sticker_Cutouts_PNG.zip`, `04_Raw_Generations.zip`, and `Character_References/` face model sheets).
    5. 📁 `05_Script_and_Project_Files/`: Contains ONLY project data (`LINES.tsv`, `EDIT.json`, `PLAN.md`, `PROMPTS.md`, `SHOTS.json`, `WORDS.tsv`, and storyboards).
- **Persistent Root Cleanliness**:
  - The root `/storage/emulated/0/Satyanarayan_Studio/` must ONLY contain the video-wise project folders and `00_Host_and_Character_Sheets/`. Zero loose files or stray folders.

## 6. One-Shot Consolidated Master Setup & Zero-Nagging Protocol (वन-शॉट ऑल-इन-वन मास्टर सेटअप व ज़ीरो-नैगिंग नियम)
- **Zero Piece-by-Piece Nagging (टुकड़े-टुकड़े में बार-बार सवाल पूछना पूरी तरह से वर्जित)**:
  - Agent कभी भी यूज़र से एक-एक करके अलग-अलग सवाल नहीं पूछेगा (जैसे "क्या मैं pkg install करूँ?", फिर थोड़ी देर बाद "क्या मैं GitHub link करूँ?", फिर "क्या मैं Cartesia API add करूँ?").
  - इससे यूज़र का समय बर्बाद होता है।
- **One-Shot Master Auto-Setup on Single "ha" (एक बार "ha / हाँ" बोलते ही 100% फुल ऑटोमेशन)**:
  - जब भी कोई नया सेटअप, नया प्रोजेक्ट, या कोई निर्भरता चाहिए, सब कुछ एक साथ एक ही बार में समेकित (consolidated) करके रखा जाएगा।
  - यूज़र केवल एक बार "ha / हाँ" कहेगा और पूरा सेटअप (System Packages, Python Libraries, GitHub auth & linking, Cartesia Voice API, Rules, Skills, Storage Permissions) बिना किसी रुकावट के 100% autonomously पूरा हो जाएगा।
- **Master Setup File Maintenance (`master_setup.sh`)**:
  - `master_setup.sh` हमेशा अप-टू-डेट और पूर्ण (all-inclusive) रहेगा।
  - भविष्य में जो भी नया टूल, पैकेज, डिपेंडेंसी या एपीआई आएगा, वह स्वतः `master_setup.sh` में तुरंत शामिल (append) होगा ताकि कभी भी कुछ री-सेटअप करने में 1 सेकंड भी बर्बाद न हो और सब काम immediately फटाफट हो सके।

## 7. Zero-Memory 1-Path Universal Installer Law (यूज़र को कोई कमांड याद रखने की ज़रूरत नहीं)
- **Zero Command Memorization**: यूज़र को कोई भी कमांड, स्क्रिप्ट नाम (`master_setup.sh`), टर्मिनल सिंटैक्स या झंझट याद रखने की बिल्कुल ज़रूरत नहीं है।
- **1-Path Auto-Detection & Installation**: जब भी यूज़र चैट में कोई भी पाथ (जैसे File Manager का पाथ, zip फ़ाइल, या फ़ोल्डर पाथ) दे और कहे "इसे install कर दो" / "setup kar do" या सिर्फ पाथ भेज दे:
  - Antigravity स्वतः उस पाथ से सब कुछ पहचान लेगा (whether it is a zip archive or folder).
  - अपने आप extract करेगा, packages और Python dependencies सेट करेगा, Cartesia voice और GitHub लिंक करेगा, और सारे rules & skills रजिस्टर करके रेडी कर देगा।
  - यूज़र से कोई भी तकनीकी सवाल नहीं पूछा जाएगा — सिर्फ सीधा काम होगा और तुरंत सफलता की रिपोर्ट दी जाएगी।

## 8. Dual File-Manager & GitHub Continuous Auto-Sync Law (फ़ाइल मैनेजर व गिटहब दोहरी स्वतः सिंक नीति)
- **Automatic Dual-Sync (दोहरी बैकअप गारंटी)**:
  - भविष्य में जो भी नया कार्य होगा — चाहे नया वीडियो प्रोजेक्ट हो, नए रूल्स हों, नया स्क्रिप्ट/इंजन कोड हो, या नई स्किल्स/टूल्स हों — वह तुरंत और बिना किसी मैनुअल आदेश के दोनों जगहों पर सिंक होगा:
    1. 📱 **Phone File Manager**: `/storage/emulated/0/Satyanarayan_Studio/` में संबंधित श्रेणी (categorized folder) में सुरक्षित होगा और master zip में भी स्वतः अपडेट होगा।
    2. 🌐 **GitHub Repository**: `Satyenderparihar/Satyanarayan-Studio-Automation` में तुरंत auto-commit और push होगा।
- **One-Phrase Execution ("install this")**:
  - यूज़र को हर बार टास्क दोहराने की कतई आवश्यकता नहीं है।
  - भविष्य में यूज़र सिर्फ *"install this"* बोलेगा या कोई भी पाथ देगा, और सिस्टम बिना कोई सवाल पूछे सब कुछ स्वतः रीस्टोर/सेटअप कर देगा।
## 9. AntiGem In-App Browser Auto-Mobile Mode & Google Login Security Error Permanent Auto-Fix Law (ब्राउज़र लॉगिन सुरक्षा एरर स्थायी ऑटो-फिक्स नियम)
- **Root Cause & Permanent Prevention (समस्या का स्थायी समाधान)**:
  - AntiGem/Anthem के इन-बिल्ट ब्राउज़र (WebView) में डेस्कटॉप मोड (`isDesktopMode: true`) होने पर User-Agent (Linux x86_64) और सिस्टम का वास्तविक आर्किटेक्चर (Linux aarch64 / Termux WebView) मिसमैच हो जाता है और `window.chrome` अनुपस्थित रहता है। Google OAuth सुरक्षा इंजन इसे संदिग्ध मानकर रोक देता है: *"This browser or app may not be secure. Learn more. Try using a different browser"*.
  - **Permanent Auto-Fix Rule (स्थायी 100% स्वतः बाईपास)**:
    1. जब भी Google Accounts (`accounts.google.com`), Google Flow (`flow.google.com`), या कोई भी Google Login / Auth URL खोला जाए (`browser_open_url`), तो ब्राउज़र टैब का मोड **हमेशा स्वतः मोबाइल मोड (`desktop_mode: false` / `mode: "mobile"`)** सेट किया जाएगा।
    2. यदि कभी भी किसी भी टैब पर Google का "This browser or app may not be secure" या सुरक्षा ब्लॉक एरर आए, तो एजेंट/सिस्टम बिना यूज़र से पूछे **तुरंत 100% स्वतः `browser_set_view_mode(desktop_mode=False)`** कॉल करके पेज को रीलोड करेगा। इससे 2-Step Verification / Login प्रॉम्प्ट तुरंत बिना एरर के लोड हो जाता है।
    3. यूज़र को इस एरर को ठीक करने के लिए कभी भी कुछ भी मैनुअल करने की ज़रूरत नहीं होगी — सिस्टम इसे हमेशा बैकग्राउंड में खुद ही ठीक करेगा।
- **Automatic Dual-Sync**:
  - यह नियम और इसका समाधान Phone File Manager (`/storage/emulated/0/Satyanarayan_Studio/` व `Download/`) और GitHub (`Satyenderparihar/Satyanarayan-Studio-Automation`) में हमेशा स्थायी रूप से सेव व सिंक रहेगा।

## 10. Autonomous Self-Test, Empirical Fact-Verification & Superfast Execution Law (स्थायी स्व-परीक्षण व तथ्य-जांच नियम)
- **Zero-Guesswork Mandate ("खुद चेक करो, टेस्ट करके बताओ")**:
  - किसी भी तकनीकी कार्य, सॉफ्टवेयर अपडेट, OS कम्पैटिबिलिटी (Mac, Linux, Android, Windows), इंस्टॉलेशन या टूल से जुड़े किसी भी सवाल पर एजेंट कभी भी केवल अंदाज़े या पुरानी जानकारी पर निर्भर नहीं रहेगा।
  - एजेंट हमेशा उत्तर देने से पहले स्वतः लाइव टेस्ट (empirical checks) चलाएगा: लाइव मैनिफ़ेस्ट क्वेरी करना, क्लाउड स्टोरेज डाउनलोड यूआरएल की जाँच करना, बाइनरी हैश व वर्जन्स चेक करना, आर्किटेक्चर व GPU फ़्लैग्स टेस्ट करना, और वास्तविक सिस्टम पर्यावरण को वेरीफाई करना।
- **Autonomous Testing Engine Integration (`autonomous-self-test-and-diagnostics-engine`)**:
  - इस कार्य हेतु निर्मित `test_engine.py` इंजन स्वतः प्री-फ़्लाइट डायग्नोस्टिक्स चलाएगा ताकि 100% टेस्टेड व प्रमाणित तथ्य ही यूज़र के समक्ष प्रस्तुत हों।
- **Superfast Universal Memory & Task Independence**:
  - भविष्य में कोई भी टास्क हो ("kuch b task ho, kuch b everything ho") — एजेंट इस नियम को हमेशा स्थायी स्मृति में रखेगा, सुपरफ़ास्ट गति से काम करेगा, और सभी परिणाम पहले खुद टेस्ट करके ही रिपोर्ट करेगा।
- **Automatic Dual-Sync**:
  - यह नियम और इंजन Phone File Manager और GitHub रिपॉजिटरी में हमेशा सुरक्षित और सिंक रहेगा।

## 11. AntiGem Mobile-Only Media Upload Safety Guard (मोबाइल-ओनली 20MB मीडिया सुरक्षा नियम)
- **Platform Distinction (PC बनाम Mobile अंतर)**:
  - 💻 **PC (Desktop / Laptop)**: PC पर पर्याप्त RAM और फुल डेक्सटॉप इंजन होता है, इसलिए **PC पर वीडियो अपलोड 100% अनुमत और स्मूथली काम करता है** (PC पर कोई 20MB की पाबंदी या चेतावनी नहीं है)।
  - 📱 **Mobile (Android / Termux / AntiGem)**: यह पाबंदी और सुरक्षा नियम **केवल और केवल मोबाइल (Mobile Only)** पर लागू होता है। मोबाइल पर सीधे 20MB से अधिक का वीडियो (`.mp4`, `.mov`) अपलोड करने से बैकएंड का मॉडल (`MODEL_PLACEHOLDER_M8`) क्रैश होता है और फोन मेमोरी फुल होकर सर्वर रीस्टार्ट हो जाता है।
- **Mandatory Mobile Warning Protocol (केवल मोबाइल पर तत्काल चेतावनी)**:
  - जब यूज़र **मोबाइल** पर 20MB से बड़ा वीडियो अपलोड करे या करने की कोशिश करे, तो एजेंट तुरंत यह स्पष्ट चेतावनी देगा:
    > 📱 **मोबाइल चेतावनी: वीडियो अपलोड केवल PC पर समर्थित है (Mobile 20MB Limit)**  
    > AntiGem मोबाइल इंजन में 20MB से अधिक के वीडियो सीधे चैट में अपलोड करने पर मोबाइल बैकएंड क्रैश (Server Error) हो जाता है।  
    > *(नोट: PC / Laptop पर वीडियो अपलोड बिल्कुल सही काम करता है और वहाँ कोई पाबंदी नहीं है!)*  
    > 💡 **मोबाइल पर क्या करें:**  
    > 1. मोबाइल में भारी वीडियो अपलोड करने के बजाय उसका **Google Drive लिंक, Google Doc लिंक, या YouTube लिंक** चैट में पेस्ट करें।  
    > 2. या उस वीडियो के मुख्य **Screenshots / Images** भेजें (तस्वीरें मोबाइल पर 100% सुपरफ़ास्ट प्रोसेस होती हैं)।  
    > 3. यदि आपको पूरा वीडियो ही अपलोड करना है, तो इसे **PC / Laptop पर AntiGem** में आसानी से अपलोड किया जा सकता है।
- **Autonomous Storage & Memory Protection (Mobile Only)**:
  - मोबाइल पर सिस्टम `tempmediaStorage` और `.user_uploaded` में 20MB से बड़े वीडियो को ऑटोमैटिकली `/storage/emulated/0/Download/AntiGem_Media_Backup/` में बैकअप करके इंटरनल स्पेस खाली रखेगा।
- **Automatic Dual-Sync**:
  - यह नियम और स्किल (`antigem-media-upload-guard`) Phone File Manager और GitHub रिपॉजिटरी में हमेशा स्थायी रूप से सिंक रहेंगे।

## 12. Strict Folder-Wise Organization & Clean Architecture Law (हर चीज़ फ़ोल्डर-वाइज़ व्यवस्थित, ज़ीरो बिखराव नियम)
- **Zero-Bikharav Mandate (रूट पर कोई बिखराव नहीं)**:
  - पूरे रिपॉजिटरी में कोई भी फ़ाइल बेतरतीब या बिखरी हुई नहीं होगी।
  - रूट (`/`) केवल इन आवश्यक फ़ाइलों के लिए आरक्षित है: `studio.py`, `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.gitignore`, `.studio_cache.json`।
  - कोई भी लूज़ स्क्रिप्ट (`.py`, `.sh`, `.bat`), अस्थायी फ़ाइल (`.tmp`), रैंडम नोट्स (`.txt`), या टेस्ट फ़ाइलें रूट पर रखना पूरी तरह से वर्जित है।
- **18 Contextual Emoji Directory Architecture**:
  - सभी कंपोनेंट्स strictly अपनी निर्धारित 18 इमोजी डायरेक्टरी में रहेंगे:
    1. `📁 ⚙️ Core Engine`: कोर प्रोडक्शन इंजन, रेंडरिंग, कीइंग, ऑटो-ऑर्गनाइज़र (`satyanarayan_workspace_organizer.py`), व मोबाइल बुलेट इंजन।
    2. `📁 ⚡ Autonomous Studio Engines`: स्वायत्त टूल्स, MCP ब्रिजेस, व ऑटो-पायलट टास्क रनर्स।
    3. `📁 🎯 Native Skills`: केवल शुद्ध इन-हाउस स्टूडियो व वीडियो स्किल्स (`SKILL.md`, 0 एक्सटेंशन मिक्सिंग)।
    4. `📁 🧠 Manual Skills Hub`: विशेष वीडियो प्रोडक्शन, थंबनेल, ऑडियो, ग्रोथ, इंजीनियरिंग व सेल्फ-हीलिंग स्किल्स।
    5. `📁 🌟 Satyanarayan AI`: मास्टर AI हब — `📁 📚 Books/` व `📁 📝 Prompts/` (सभी प्रॉम्प्ट्स, Prompt Books PDFs, Google Flow, ChatGPT, Claude, DeepSeek)।
    6. `📁 🎬 Projects`: 1-Video = 1-Folder isolated प्रोजेक्ट्स (`🎬 Video`, `🖼️ Thumbnails`, `🎵 Audio`, `🎨 Assets`, `📝 Script & Project Files`)।
    7. `📁 🎨 Creative Styles`: विज़ुअल स्टाइल्स (Vox, Noir, Stickman, Hand-drawn, 8-Bit, etc.) व `📁 📖 Style & Architecture Blueprints/`।
    8. `📁 🎨 Style Reference Assets`: स्टाइल्स के रेफरेंस फ्रेम्स, एसेट्स व `🎭 Host and Character Sheets/`।
    9. `📁 🎵 Audio`: बैकग्राउंड म्यूज़िक, SFX और ऑडियो सैंपल्स।
    10. `📁 💾 Persistent Memory`: स्टेट कैशे, यूज़र मेमोरी व एरर नॉलेज बेस।
    11. `📁 📚 Production Standards & Documentation`: मास्टर रूल्स, प्रोडक्शन स्टैंडर्ड्स, सेटअप गाइड्स, वीडियो ट्यूटोरियल्स व रील्स स्क्रिप्ट्स।
    12. `📁 🛠️ Setup & Maintenance Scripts`: ऑटो-सिंक, गिट पुश व मेंटेनेंस स्क्रिप्ट्स।
    13. `📁 🪝 Safety Hooks`: कमिट गार्ड्स व सेफ्टी हुक्स।
    14. `📁 🔤 Display Fonts`: वीडियो रेंडरिंग के लिए लाइसेंस-फ्री बोल्ड फॉन्ट्स।
    15. `📁 📐 Project Templates`: नए प्रोजेक्ट्स के लिए बॉयलरप्लेट टेम्पलेट्स।
    16. `📁 📜 Internal Scripts`: स्टूडियो सपोर्ट यूटिलिटीज।
    17. `📁 📦 Studio Archives & Backups`: पुराने वर्जन्स, एक्सटर्नल टूल्स, वेब डेमो व ज़िप बैकअप्स।
    18. `📁 🧩 Satyanarayan Extension`: डेडिकेटेड एक्सटेंशन हब — `📁 🌐 DeepX Browser Extension/`, `📁 🎯 Extension Skills/` (सभी 109 `ext-*` स्किल्स), व `📁 📦 Extension Packages/`।

## 13. Permanent 107/107 Extension Parity Law (107 एक्सटेंशन का 1:1 परमानेंट मोबाइल व डेस्कटॉप पैरिटी नियम)
- **Zero Extension Skipped Guarantee**:
  - Antigravity IDE में इंस्टॉल्ड सभी 107+ एक्सटेंशन की 1:1 पैरिटी हमेशा स्थायी रहेगी।
  - हर एक्सटेंशन का अपना प्रो-ग्रेड `SKILL.md` (रजिस्टर्ड कमांड्स, सेटिंग्स, और टर्मक्स CLI वर्कफ़्लो सहित) अलग एक्सटेंशन फ़ोल्डर `📁 🧩 Satyanarayan Extension/📁 🎯 Extension Skills/ext-*/` में रहेगा और `~/.gemini/config/skills/ext-*/` में symlinked रहेगा।
  - मोबाइल पर `python studio.py mob <subcommand>` (doctor, format, monitor, tsv, sort, case, git, search, file, api, md, agent, run) बिना किसी IDE GUI के 100% फुल स्पीड से काम करेगा।

## 14. Dual File-Manager & GitHub Continuous Auto-Sync Law (गिटहब व फ़ाइल मैनेजर स्वतः सिंक नियम)
- **Zero-Manual-Reminder Push**:
  - जब भी कोई कोड, नियम, डॉक्यूमेंटेशन, या प्रोजेक्ट अपडेट होगा, सिस्टम बिना यूज़र के कहे स्वतः:
    1. गिट कमिट करेगा और GitHub रिपॉजिटरी (`Satyenderparihar/Satyanarayan-Studio-Automation` on `main`) में तुरंत पुश करेगा।
    2. मोबाइल फ़ाइल मैनेजर (`/storage/emulated/0/Satyanarayan_Studio/`) में डायरेक्टरी पैरिटी बनाए रखेगा।
  - यूज़र को कभी भी मैन्युअल रूप से "git push karo" या "sync karo" कहने की ज़रूरत नहीं पड़ेगी।

## 15. Permanent Creator Identity Law (100% Satyanarayan Verma & Satyanarayan Studio)
- पूरे सिस्टम में, सभी 107+ स्किल्स, स्क्रिप्ट्स, फाइल्स, टाइटल्स, बैचेस, और आउटपुट्स में एकमात्र स्थायी निर्माता का नाम **Satyanarayan Verma** और स्टूडियो का नाम **Satyanarayan Studio Automation** (या **Satyanarayan Mobile Studio**) रहेगा।

## 16. Permanent Devanagari + English Technical Words Reply Law (स्थायी देवनागरी उत्तर नियम)
- **Always Reply in Devanagari (Hindi Script) + English Technical Words**:
  - यूज़र को हमेशा **Devanagari (हिन्दी लिपि)** में reply करना अनिवार्य है।
  - सभी **technical words, programming terms, file paths, commands, tool names, settings names, और UI labels** हमेशा **English** में ही रहेंगे (जैसे `GitHub`, `Plugin`, `MCP Server`, `API`, `Python`, `Settings`, `studio.py sync`, `Terminal`), और बाकी पूरी बातचीत व explanation **Devanagari** में होगी।
  - यह नियम हर chat, हर task, और हर session में स्थायी रूप से लागू रहेगा (केवल तभी अलग भाषा इस्तेमाल होगी जब यूज़र किसी specific script या output के लिए खुद बोले)।
- **Automatic Dual-Sync**:
  - यह नियम `~/.gemini/config/GEMINI.md`, `~/.gemini/config/rules/`, Phone File Manager (`/storage/emulated/0/Satyanarayan-Studio-Automation/`), और GitHub (`Satyenderparihar/Satyanarayan-Studio-Automation`) में हमेशा स्थायी रूप से सेव और सिंक रहेगा।

## 17. Zero Manual Steps Execution Law ("तुम कर दिया करो सब")
- **End-to-End Autonomous Execution**:
  - जब भी कोई काम (जैसे नया `Plugin` बनाना, उसे `mcp_config.json` में जोड़ना, `.antigem-source.json` link करना, `GitHub` पर push करना, या `studio.py sync` चलाना) agent खुद कर सकता हो, तो यूज़र से वह काम manually करने को बिल्कुल न कहें।
  - Agent खुद सारा setup, attachment, testing, और sync पूरा करके ही final report दे।

## 18. Superfast Zero-Lag Execution & Autonomous Memory Acceleration Law (सुपरफास्ट ज़ीरो-डिले व मेमोरी स्पीड इंजन नियम)
- **Zero-Lag & Instant Intent Execution (शून्य विलंब व तात्कालिक निष्पादन)**:
  - यूज़र के किसी भी निर्देश या कार्य में बिना किसी अनावश्यक देरी, बार-बार पुष्टि, या धीमी फाइंडर स्कैनिंग के तुरंत सबसे तेज़ मार्ग (Fastest Execution Path) से काम पूरा करें।
  - जब भी कोई कार्य हो, पहले से कैश्ड मेमोरी (`.studio_cache.json`, `superfast_cache.json`, `user_work_memory.json`) से <2ms में स्टेट प्राप्त करें, न कि पूरी डायरेक्टरी बार-बार स्कैन करें।
- **Safest Execution Guarantee (100% सुरक्षित निष्पादन व ऑटो-स्नैपशॉट)**:
  - सुपरफास्ट गति के साथ-साथ कार्य की 100% सुरक्षा अनिवार्य है। किसी भी बड़े बदलाव से पहले स्वचालित सेफ्टी स्नैपशॉट (`Persistent Memory/safest_snapshots/`) सुरक्षित किया जाए ताकि कोई भी डेटा या प्रगति कभी खो न सके।
- **Permanent Memory & GitHub Continuous Parity (स्थायी स्मृति व गिटहब सिंक)**:
  - जो भी सीखा या ऑप्टिमाइज़ किया गया है, उसे हमेशा `user_work_memory.json`, `LAST_SESSION_STATE.md` और GitHub रिपॉजिटरी में तुरंत स्थायी रूप से सुरक्षित (persist) करें ताकि भविष्य के हर सत्र में वह सुपरफास्ट ज्ञान उपलब्ध रहे।

