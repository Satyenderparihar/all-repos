---
name: ext-github-copilot-chat
description: AI chat features powered by Copilot
version: 0.20.0
type: extension_parity_skill
author: GitHub
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ GitHub Copilot Chat — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Predictive AI Code & Chat Assistant  
> 📦 **Extension ID**: `github.copilot-chat` (v0.20.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `github.copilot-chat` |
| **Display Name** | `GitHub Copilot Chat` |
| **Publisher** | `GitHub` |
| **Version** | `v0.20.0` |
| **Categories** | `AI, Chat, Programming Languages, Machine Learning` |
| **Headless CLI Command** | `python studio.py mob agent copilot` |

---

## 📖 What This Extension Does
AI chat features powered by Copilot

### 🌟 Key Highlights & Capabilities
- [Sign up for your free GitHub Copilot trial](https://github.com/settings/copilot?utm_source=vscode-chat-readme&utm_medium=third&utm_campaign=2024q3-em-MSFT-signup)**
- If you're using Copilot for your business, check out [Copilot Business](https://docs.github.com/en/copilot/copilot-business/about-github-copilot-business) and [Copilot Enterprise](https://docs.github.com/en/copilot/github-copilot-enterprise/overview/about-github-copilot-enterprise)
- [Get started with Copilot in VS Code tutorial](https://code.visualstudio.com/docs/copilot/getting-started)**
- [Copilot Chat quickstart video](https://www.youtube.com/watch?v=3surPGP7_4o)** to learn Copilot Chat in less than 4 minutes
- [VS Code Copilot Series on YouTube](https://www.youtube.com/playlist?list=PLj6YeMhvp2S5_hvBl2SE-7YCHYlLQ0bPt)**
- [FAQ](https://code.visualstudio.com/docs/copilot/faq)**

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `github.copilotChat.signIn` | Sign in to GitHub.com | GitHub Copilot Chat |
| `github.copilotChat.signInGHE` | Sign in to GHE.com | GitHub Copilot Chat |
| `github.copilotChat.signInChoose` | Sign in to... | GitHub Copilot Chat |
| `github.copilot.chat.explain` | %github.copilot.command.explainThis% | GitHub Copilot |
| `github.copilot.chat.explain.palette` | %github.copilot.command.explainThis% | GitHub Copilot |
| `github.copilot.interactiveEditor.review` | %github.copilot.command.reviewThis% | GitHub Copilot |
| `github.copilot.interactiveEditor.review.apply` | %github.copilot.command.applyReviewSuggestion% | GitHub Copilot |
| `github.copilot.interactiveEditor.review.applyAndNext` | %github.copilot.command.applyReviewSuggestionAndNext% | GitHub Copilot |

*(Plus 30 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `github.copilot.editor.enableCodeActions` | `boolean` | %github |
| `github.copilot.renameSuggestions.triggerAutomatically` | `boolean` | %github |
| `github.copilot.chat.localeOverride` | `string` | %github |
| `github.copilot.chat.welcomeMessage` | `string` | %github |
| `github.copilot.chat.terminalChatLocation` | `string` | %github |
| `github.copilot.chat.scopeSelection` | `boolean` | %github |

*(Supports 15 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob agent copilot
```

### 💡 Mobile Execution Details
- **Headless Action**: Headless code synthesis and script completion engine mapped from GitHub Copilot workflows.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob agent copilot --complete 'def generate_shot_list():'
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered during rapid script scaffolding and automated code completion.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
