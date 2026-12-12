---
name: antigem-media-upload-guard
description: AntiGem Mobile-Only 20MB Media Upload Safety Guard and Server Crash Prevention Engine. Active strictly on Android/Mobile where video summarizer and memory are constrained. On PC (Desktop/Laptop), video uploads are completely unrestricted.
---

# AntiGem Mobile-Only Media Upload Safety Guard & Crash Prevention Engine

> 📱 **Platform Scope**: **MOBILE ONLY** (Android / Termux / AntiGem Mobile App).
> 💻 **PC Scope**: **UNRESTRICTED** — PC (Desktop/Laptop) has ample RAM and fully supports heavy video uploads without errors.
> 🛡️ **Core Purpose**: Protect the mobile Antigravity backend from crashing on large video uploads (>20MB) and mobile video summarizer bugs (`MODEL_PLACEHOLDER_M8`).
> ⚡ **Execution**: Zero-Downtime, Immediate User Warning on Mobile, and Autonomous Storage Cleanup.

---

## 🚨 PLATFORM DISTINCTION (PC vs. MOBILE)

1. **PC (Desktop / Laptop)**:
   - Full 16GB–64GB RAM and desktop Antigravity environment.
   - **Video Uploads**: Fully allowed, supported, and processed without limitation.
   - **No Warning Needed on PC**: The user can freely upload video files directly.

2. **Mobile (Android / Termux / AntiGem)**:
   - Constrained mobile RAM (6GB–8GB shared with Android OS, zRAM, and Chromium WebView).
   - On mobile, `media_summary_generation.go` attempts to call `MODEL_PLACEHOLDER_M8` which causes an unmapped model crash, 18+ seconds latency, and triggers Android Low Memory Killer (`lmkd`).
   - Therefore, the **20MB limit and warning apply STRICTLY on Mobile**.

---

## 📋 DIRECTORIAL ENFORCEMENT & WARNING LAW (MOBILE ONLY)

When running on **Mobile (Android / Termux)**, if the user uploads a video file (`.mp4`, `.mov`, `.mkv`, `.webm`) or a file **> 20MB**:

1. **Do not let the mobile engine loop and crash on raw video parsing**.
2. Immediately output the platform-specific warning:

```markdown
> 📱 **मोबाइल चेतावनी: वीडियो अपलोड केवल PC पर समर्थित है (Mobile 20MB Limit)**
> AntiGem मोबाइल इंजन में 20MB से अधिक के वीडियो सीधे चैट में अपलोड करने पर मोबाइल बैकएंड क्रैश (Server Error) हो जाता है।
> *(नोट: PC / Laptop पर वीडियो अपलोड बिल्कुल सही काम करता है और वहाँ कोई पाबंदी नहीं है!)*
> 
> 💡 **मोबाइल पर क्या करें:**
> 1. मोबाइल में भारी वीडियो अपलोड करने के बजाय उसका **Google Drive लिंक, Google Doc लिंक, या YouTube लिंक** चैट में पेस्ट करें।
> 2. या उस वीडियो के मुख्य **Screenshots / Images** भेजें (तस्वीरें मोबाइल पर सुपरफ़ास्ट प्रोसेस होती हैं)।
> 3. यदि आपको पूरा वीडियो ही अपलोड करना है, तो आप इसे **PC / Laptop पर AntiGem** में खोलकर अपलोड कर सकते हैं।
```

---

## 🧹 AUTONOMOUS MOBILE STORAGE SANITIZATION

- Purges bloated video files (>20MB) from `antigravity-cli/brain/tempmediaStorage` and backs them up into `/storage/emulated/0/Download/AntiGem_Media_Backup/`.
- `~/.local/bin/boost-ram`: Automatically flushes temporary media storage to keep mobile RSS below 220MB.
