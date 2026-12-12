---
name: youtube-skills
description: Fetches transcripts, searches channels/playlists, and extracts key chapters directly inside your agent session without API tokens.
category: 🎥 Video & Transcript Intelligence
upstream: https://github.com/ZeroPointRepo/youtube-skills
pricing: 100% Free ($0)
hardware_requirements:
  ram: "< 40 MB"
  disk: "< 20 MB"
---

# #03 youtube-skills

> 🏷️ **Category**: 🎥 Video & Transcript Intelligence  
> 🔗 **Official Upstream**: [https://github.com/ZeroPointRepo/youtube-skills](https://github.com/ZeroPointRepo/youtube-skills)  
> 💰 **Cost**: 100% Free ($0)  
> 🛡️ **Hardware Resource Requirement**: RAM < 40 MB | Disk < 20 MB

---

## 📖 हिन्दी विवरण (Overview in Hindi)
किसी भी YouTube video का transcript, timestamp chapters, और channel metadata पलक झपकते ही agent context में load करता है।

## ⚡ Key Capabilities & Features
- **Zero YouTube API key requirement (native transcript parser)**: Zero YouTube API key requirement (native transcript parser)
- **Automatic timestamped chapter generation & summarization**: Automatic timestamped chapter generation & summarization
- **Supports multilingual subtitle extraction (Hindi, English, Spanish, etc.)**: Supports multilingual subtitle extraction (Hindi, English, Spanish, etc.)
- **Extracts video descriptions, tags, and creator metadata**: Extracts video descriptions, tags, and creator metadata

---

## 🚀 How to Install & Run (CLI Usage)

```bash
# Install skill
hermes skill install youtube-skills && youtube-skills transcript 'https://youtu.be/xyz'
```

## 💻 Cross-Platform Support
- 🍎 **Mac (Apple Silicon & Intel)**: Fully supported natively via zsh / brew.
- 🪟 **Windows 10/11**: Supported via PowerShell / WSL2 / CMD (`install.bat`).
- 📱 **Mobile (Android Termux / AntiGem)**: 100% lightweight headless mode verified.
