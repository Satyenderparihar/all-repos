---
name: SkillClaw
description: Skill curator and evolver that auto-extracts, deduplicates, and synchronizes agent learnings across workspaces and devices.
category: 🧬 Agent Skill Evolution & Deduplication
upstream: https://github.com/AMAP-ML/SkillClaw
pricing: 100% Free ($0)
hardware_requirements:
  ram: "< 60 MB"
  disk: "< 20 MB"
---

# #15 SkillClaw

> 🏷️ **Category**: 🧬 Agent Skill Evolution & Deduplication  
> 🔗 **Official Upstream**: [https://github.com/AMAP-ML/SkillClaw](https://github.com/AMAP-ML/SkillClaw)  
> 💰 **Cost**: 100% Free ($0)  
> 🛡️ **Hardware Resource Requirement**: RAM < 60 MB | Disk < 20 MB

---

## 📖 हिन्दी विवरण (Overview in Hindi)
Agent की नई सीखी हुई skills को automatically analyze, refine और organize करके master library में sync करता है।

## ⚡ Key Capabilities & Features
- **Auto-extracts implicit agent skills from conversation transcripts**: Auto-extracts implicit agent skills from conversation transcripts
- **Semantic deduplication**:  detects and merges overlapping skill definitions
- **Cross-device sync**:  keeps PC and Mobile skill libraries in perfect harmony
- **Generates standard `SKILL.md` playbooks with YAML metadata**: Generates standard `SKILL.md` playbooks with YAML metadata

---

## 🚀 How to Install & Run (CLI Usage)

```bash
# Install skill
hermes skill install skillclaw && skillclaw evolve --dedupe
```

## 💻 Cross-Platform Support
- 🍎 **Mac (Apple Silicon & Intel)**: Fully supported natively via zsh / brew.
- 🪟 **Windows 10/11**: Supported via PowerShell / WSL2 / CMD (`install.bat`).
- 📱 **Mobile (Android Termux / AntiGem)**: 100% lightweight headless mode verified.
