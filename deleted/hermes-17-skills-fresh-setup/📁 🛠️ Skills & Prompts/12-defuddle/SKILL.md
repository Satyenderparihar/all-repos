---
name: defuddle
description: Strips out clutter, ads, navigation bars, and cookie notices, formatting web articles into clean Markdown for token-efficient LLM ingestion.
category: 🧹 Web Page Decluttering & Token Compressor
upstream: https://github.com/kepano/defuddle
pricing: 100% Free ($0)
hardware_requirements:
  ram: "< 20 MB"
  disk: "< 10 MB"
---

# #12 defuddle

> 🏷️ **Category**: 🧹 Web Page Decluttering & Token Compressor  
> 🔗 **Official Upstream**: [https://github.com/kepano/defuddle](https://github.com/kepano/defuddle)  
> 💰 **Cost**: 100% Free ($0)  
> 🛡️ **Hardware Resource Requirement**: RAM < 20 MB | Disk < 10 MB

---

## 📖 हिन्दी विवरण (Overview in Hindi)
Obsidian CEO Steph Ango द्वारा बनाया गया टूल जो web pages से ads, header/footer हटाकर सिर्फ pure markdown निकालता है।

## ⚡ Key Capabilities & Features
- **Reduces web page token footprint by 70% to 90%**: Reduces web page token footprint by 70% to 90%
- **Strips ads, tracking scripts, navigation clutter, and cookie banners**: Strips ads, tracking scripts, navigation clutter, and cookie banners
- **Outputs semantic GitHub Flavored Markdown (GFM)**: Outputs semantic GitHub Flavored Markdown (GFM)
- **Ultra-fast local execution with zero remote API latency**: Ultra-fast local execution with zero remote API latency

---

## 🚀 How to Install & Run (CLI Usage)

```bash
# Install skill
hermes skill install defuddle && defuddle 'https://news.ycombinator.com/item?id=xyz'
```

## 💻 Cross-Platform Support
- 🍎 **Mac (Apple Silicon & Intel)**: Fully supported natively via zsh / brew.
- 🪟 **Windows 10/11**: Supported via PowerShell / WSL2 / CMD (`install.bat`).
- 📱 **Mobile (Android Termux / AntiGem)**: 100% lightweight headless mode verified.
