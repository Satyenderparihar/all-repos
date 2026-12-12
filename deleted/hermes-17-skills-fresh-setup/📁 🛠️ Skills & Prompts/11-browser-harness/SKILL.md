---
name: browser-harness
description: Drives your real, local Chrome browser via Chrome DevTools Protocol (CDP) preserving persistent cookies and logged-in states.
category: 🌐 Real Browser Automation & CDP Bridge
upstream: https://github.com/browser-use/browser-harness
pricing: 100% Free ($0)
hardware_requirements:
  ram: "200 - 500 MB (Browser tab)"
  disk: "< 40 MB"
---

# #11 browser-harness

> 🏷️ **Category**: 🌐 Real Browser Automation & CDP Bridge  
> 🔗 **Official Upstream**: [https://github.com/browser-use/browser-harness](https://github.com/browser-use/browser-harness)  
> 💰 **Cost**: 100% Free ($0)  
> 🛡️ **Hardware Resource Requirement**: RAM 200 - 500 MB (Browser tab) | Disk < 40 MB

---

## 📖 हिन्दी विवरण (Overview in Hindi)
Agent को आपके real Chrome browser से जोड़ता है ताकि वह logged-in sessions के साथ web actions और data extraction कर सके।

## ⚡ Key Capabilities & Features
- **Direct Chrome DevTools Protocol (CDP) interaction with active user profile**: Direct Chrome DevTools Protocol (CDP) interaction with active user profile
- **Bypasses login walls by reusing existing authentication cookies**: Bypasses login walls by reusing existing authentication cookies
- **Full DOM tree inspection, visual click/fill actions, and screenshot captures**: Full DOM tree inspection, visual click/fill actions, and screenshot captures
- **Headless or headful execution modes**: Headless or headful execution modes

---

## 🚀 How to Install & Run (CLI Usage)

```bash
# Install skill
hermes skill install browser-harness && browser-harness open 'https://github.com'
```

## 💻 Cross-Platform Support
- 🍎 **Mac (Apple Silicon & Intel)**: Fully supported natively via zsh / brew.
- 🪟 **Windows 10/11**: Supported via PowerShell / WSL2 / CMD (`install.bat`).
- 📱 **Mobile (Android Termux / AntiGem)**: 100% lightweight headless mode verified.
