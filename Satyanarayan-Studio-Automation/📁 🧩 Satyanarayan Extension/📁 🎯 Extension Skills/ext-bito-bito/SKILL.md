---
name: ext-bito-bito
description: Agentic, codebase-aware AI Code Reviews in your IDE. Bito reviews code instantly without creating a pull request. Catch bugs early, improve quality, and ship faster. Try for free.
version: 1.6.8
type: extension_parity_skill
author: Bito
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Bito AI Code Reviews — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Fast AI Code Explainer & Reviewer  
> 📦 **Extension ID**: `bito.bito` (v1.6.8)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `bito.bito` |
| **Display Name** | `Bito AI Code Reviews` |
| **Publisher** | `Bito` |
| **Version** | `v1.6.8` |
| **Categories** | `Programming Languages, Linters, Formatters, Machine Learning, Education, Testing` |
| **Headless CLI Command** | `python studio.py mob agent bito` |

---

## 📖 What This Extension Does
Agentic, codebase-aware AI Code Reviews in your IDE. Bito reviews code instantly without creating a pull request. Catch bugs early, improve quality, and ship faster. Try for free.

### 🌟 Key Highlights & Capabilities
- h1   {text-align: left; font-size: 28px; margin-bottom: 0px}
- h2   {text-align: left; font-size: 22px; margin-bottom: 0px}
- h3   {text-align: left; font-size: 18px; margin-bottom: 0px}
- AI Code Reviews in your IDE and Git

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `bito.updateBinary` | Bito: Install BitoWingman | Bito |
| `bito.show.wingman` | Bito: Show Wingman | Bito AI Code Reviews |
| `bito.showInSeparateTab` | Show Bito Extension in Separate Tab | Bito AI Code Reviews |
| `bito.diffView.acceptChange` | Accept Change | Bito AI Code Reviews |
| `bito.diffView.rejectChange` | Reject Change | Bito AI Code Reviews |
| `bito.menu.performanceCheck` | Performance Check | Bito AI Code Reviews |
| `bito.menu.securityCheck` | Security Check | Bito AI Code Reviews |
| `bito.menu.styleCheck` | Style Check | Bito AI Code Reviews |

*(Plus 18 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `bitoAI.allowSelfSignedCertificates` | `boolean` | Allow downloading from servers with self-signed certificates (not |
| `bitoAI.appearance.theme` | `string` | Select the predefined 'Light' or 'Dark' theme, or opt for an 'Ada |
| `bitoAI.appearance.fontSize (Match with IDE Font)` | `boolean` | Enable to match the font size with that of the IDE |
| `bitoAI.appearance.fontSize` | `number` | Specify the base font size in pixels |
| `bitoAI.openInExtendedWindow.enableExtendedWindow` | `string` | Open the Bito extension in your preferred view: side panel, new w |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob agent bito
```

### 💡 Mobile Execution Details
- **Headless Action**: Generates quick function summaries, test stubs, and unit test validations with zero memory overhead.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob agent bito --explain core/key.py
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered during code review or when generating test harnesses.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
