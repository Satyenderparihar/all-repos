---
name: loopy
description: Self-healing recursive task execution loops with state checkpoints, failure backoff, and automatic git rollbacks.
category: 🔁 Recursive Task Loops & Self-Healing
upstream: https://github.com/loopy-agent/loopy
pricing: 100% Free ($0)
hardware_requirements:
  ram: "< 40 MB"
  disk: "< 15 MB"
---

# #13 loopy

> 🏷️ **Category**: 🔁 Recursive Task Loops & Self-Healing  
> 🔗 **Official Upstream**: [https://github.com/loopy-agent/loopy](https://github.com/loopy-agent/loopy)  
> 💰 **Cost**: 100% Free ($0)  
> 🛡️ **Hardware Resource Requirement**: RAM < 40 MB | Disk < 15 MB

---

## 📖 हिन्दी विवरण (Overview in Hindi)
Agent के लिए fail-safe loop engine जो errors आने पर घबराए बिना diagnose करता है, retry करता है, या rollback करता है।

## ⚡ Key Capabilities & Features
- **Iterative loop**:  Attempt -> Verify -> Keep or Discard git state
- **Exponential backoff and anti-infinite-loop circuit breakers**: Exponential backoff and anti-infinite-loop circuit breakers
- **Granular step-level checkpointing for zero progress loss**: Granular step-level checkpointing for zero progress loss
- **Automatic diagnostic error classification**: Automatic diagnostic error classification

---

## 🚀 How to Install & Run (CLI Usage)

```bash
# Install skill
hermes skill install loopy && loopy run 'Refactor legacy database layer'
```

## 💻 Cross-Platform Support
- 🍎 **Mac (Apple Silicon & Intel)**: Fully supported natively via zsh / brew.
- 🪟 **Windows 10/11**: Supported via PowerShell / WSL2 / CMD (`install.bat`).
- 📱 **Mobile (Android Termux / AntiGem)**: 100% lightweight headless mode verified.
