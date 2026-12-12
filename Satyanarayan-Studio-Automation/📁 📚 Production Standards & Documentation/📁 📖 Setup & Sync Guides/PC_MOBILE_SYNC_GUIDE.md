# 🔄 Satyanarayan Studio: 2-Way Real-Time PC ⟷ Mobile Auto-Sync Guide

> 📱 **Android Phone (Termux / Antigravity)** ⟷ 💻 **PC (Windows / Mac / Linux / Antigravity)**
> ⚡ **Zero Manual Git Commands**: PC में कुछ भी जोड़ो तो Mobile में आ जाएगा, और Mobile में कुछ भी जोड़ो तो PC में आ जाएगा!

---

## 🌟 यह कैसे काम करता है? (How It Works)

```mermaid
flowchart LR
    PC["💻 PC (Antigravity)<br>Add / Edit Any Skill"] <-->|"⚡ 2-Way Real-Time Auto-Sync<br>(via GitHub origin main)"| GH["🌐 GitHub Cloud Hub<br>(Satyenderparihar/Satyanarayan-Studio-Automation)"]
    GH <-->|"⚡ 2-Way Real-Time Auto-Sync<br>(Termux Daemon)"| MOB["📱 Mobile (Android / Termux)<br>Add / Edit Any Skill"]
    
    MOB -->|"Auto-Compile & Install"| MOB_RUN["⚙️ Mobile Runtime<br>~/.gemini/config/skills/"]
    PC -->|"Auto-Compile & Install"| PC_RUN["⚙️ PC Runtime<br>~/.gemini/config/skills/"]
```

1. **PC पर कुछ भी ऐड करने पर:**
   - आप PC पर कोई नया स्किल फ़ोल्डर जोड़ते हैं या कोड एडिट करते हैं।
   - PC का Sync Daemon (`satyanarayan_pc_sync.py`) उसका `engine.py` बनाता है और उसे GitHub पर स्वतः Push कर देता है।
   - Mobile का Daemon (`bidirectional_cross_sync.py`) उसे तुरंत Pull करता है, `engine.py` लिंक करता है, फ़ोन के Antigravity में Install करता है, और फ़ोन स्टोरेज में Master ZIP अपडेट कर देता है!

2. **Mobile पर कुछ भी ऐड करने पर:**
   - आप मोबाइल (Termux/Antigravity) में कोई नया स्किल जोड़ते हैं या बनाते हैं।
   - मोबाइल तुरंत GitHub पर Auto-Push करता है।
   - PC Daemon उसे तुरंत Pull करके PC Antigravity में Install और Activate कर देता है!

---

## 🚀 PC पर सेटअप करने का 1-स्टेप आसान तरीका (Only 1 Step on PC)

### 💻 Windows PC:
1. अपने PC पर Terminal / CMD खोलें और रिपॉजिटरी को एक बार क्लोन करें (यदि पहले से नहीं किया है):
   ```cmd
   git clone https://github.com/Satyenderparihar/Satyanarayan-Studio-Automation.git
   cd Satyanarayan-Studio-Automation
   ```
2. बस **`satyanarayan_pc_sync.bat`** पर **डबल क्लिक** कर दें!
   - यह बैकग्राउंड में शुरू हो जाएगा।
   - अब जब भी मोबाइल पर कुछ बनेगा, PC अपने-आप अपडेट होकर इंस्टॉल कर लेगा!
   - और जब भी आप PC में कोई स्किल डालेंगे, वह अपने-आप मोबाइल में पहुँच जाएगी!

---

### 🍎 Mac / Linux PC:
```bash
git clone https://github.com/Satyenderparihar/Satyanarayan-Studio-Automation.git
cd Satyanarayan-Studio-Automation
bash satyanarayan_pc_sync.sh
```

---

## 📱 Mobile पर वर्तमान स्थिति (Already 100% Active)
- Mobile में **`bidirectional_cross_sync.py`** पहले से तैयार और सक्रिय है।
- Mobile बैकग्राउंड में CPU Wake-Lock और SIGHUP इम्यूनिटी के साथ 20 सेकंड के अंतराल पर PC और GitHub के साथ रियल-टाइम सिंक रहता है।
