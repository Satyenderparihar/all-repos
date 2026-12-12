---
name: ext-yatki-vscode-surround
description: A simple yet powerful extension to add wrapper templates around your code blocks.
version: 1.1.2
type: extension_parity_skill
author: yatki
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Surround — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Surround Headless Automation  
> 📦 **Extension ID**: `yatki.vscode-surround` (v1.1.2)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `yatki.vscode-surround` |
| **Display Name** | `Surround` |
| **Publisher** | `yatki` |
| **Version** | `v1.1.2` |
| **Categories** | `Snippets, Other` |
| **Headless CLI Command** | `python studio.py mob vscode-surro` |

---

## 📖 What This Extension Does
A simple yet powerful extension to add wrapper templates around your code blocks.

### 🌟 Key Highlights & Capabilities
- Supports **language identifiers** 🚀**New!**
- Supports **multi** selections
- Fully **customizable**
- Custom** wrapper snippets
- You can assign **shortcuts** for _each_ wrapper snippets separately
- Nicely formatted

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `surround.with` | Surround With | Surround |
| `surround.with.if` | if | Surround With |
| `surround.with.ifElse` | if/else | Surround With |
| `surround.with.tryCatch` | try/catch | Surround With |
| `surround.with.tryFinally` | try/finally | Surround With |
| `surround.with.tryCatchFinally` | try/catch/finally | Surround With |
| `surround.with.for` | for | Surround With |
| `surround.with.fori` | fori | Surround With |

*(Plus 16 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `surround.showOnlyUserDefinedSnippets` | `boolean` | Disables default snippets that comes with the extension and shows |
| `surround.showRecentlyUsedFirst` | `boolean` | Recently used snippets will be displayed on top |
| `surround.custom` | `object` | Configuration option |
| `surround.with.if` | `object` | Configuration option |
| `surround.with.ifElse` | `object` | Configuration option |
| `surround.with.tryCatch` | `object` | Configuration option |

*(Supports 26 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-surro
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Surround on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-surro
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Surround capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
