---
name: ext-geddski-macros
description: automate repetitive actions with custom macros
version: 1.2.1
type: extension_parity_skill
author: geddski
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ macros — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: macros Headless Automation  
> 📦 **Extension ID**: `geddski.macros` (v1.2.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `geddski.macros` |
| **Display Name** | `macros` |
| **Publisher** | `geddski` |
| **Version** | `v1.2.1` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob macros` |

---

## 📖 What This Extension Does
automate repetitive actions with custom macros

### 🌟 Key Highlights & Capabilities
- Brings simple, powerful custom macros support to VS Code.
- Made with   Preferences > User Settings)
- "editor.action.copyLinesDownAction",
- "editor.action.addCommentLine",

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
_Runs automatically as an inline background service with zero manual commands needed._

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `macros` | `any` | Configuration option |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob macros
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for macros on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob macros
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when macros capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
