---
name: ext-github-copilot
description: Your AI pair programmer
version: 1.250.0
type: extension_parity_skill
author: GitHub
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ GitHub Copilot — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Predictive AI Code & Chat Assistant  
> 📦 **Extension ID**: `github.copilot` (v1.250.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `github.copilot` |
| **Display Name** | `GitHub Copilot` |
| **Publisher** | `GitHub` |
| **Version** | `v1.250.0` |
| **Categories** | `AI, Chat, Programming Languages, Machine Learning` |
| **Headless CLI Command** | `python studio.py mob agent copilot` |

---

## 📖 What This Extension Does
Your AI pair programmer

### 🌟 Key Highlights & Capabilities
- [Sign up for your free GitHub Copilot trial](https://github.com/settings/copilot?utm_source=vscode-completions-readme&utm_medium=third&utm_campaign=2024q3-em-MSFT-signup)**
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
| `github.copilot.acceptCursorPanelSolution` | Accept panel suggestion at the cursor | GitHub Copilot |
| `github.copilot.signIn` | Sign In | GitHub Copilot |
| `github.copilot.previousPanelSolution` | Navigate to the previous panel suggestion | GitHub Copilot |
| `github.copilot.nextPanelSolution` | Navigate to the next panel suggestion | GitHub Copilot |
| `github.copilot.generate` | Open Completions Panel | GitHub Copilot |
| `github.copilot.toggleCopilot` | Enable/Disable Copilot completions | GitHub Copilot |
| `github.copilot.sendFeedback` | Send Feedback | GitHub Copilot |
| `github.copilot.collectDiagnostics` | Collect Diagnostics | GitHub Copilot |

*(Plus 1 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `github.copilot.advanced` | `object` | Configuration option |
| `github.copilot.enable` | `object` | Enable or disable Copilot completions for specified [languages](h |
| `github.copilot.inlineSuggest.enable` | `boolean` | Show inline suggestions |
| `github.copilot.editor.enableAutoCompletions` | `boolean` | Automatically show inline completions |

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
