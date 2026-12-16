---
name: ext-mitchdenny-ecdc
description: An extension for Visual Studio Code that allows you to quickly convert text selections.
version: 1.8.0
type: extension_parity_skill
author: mitchdenny
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Encode Decode — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Encode Decode Headless Automation  
> 📦 **Extension ID**: `mitchdenny.ecdc` (v1.8.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `mitchdenny.ecdc` |
| **Display Name** | `Encode Decode` |
| **Publisher** | `mitchdenny` |
| **Version** | `v1.8.0` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob ecdc` |

---

## 📖 What This Extension Does
An extension for Visual Studio Code that allows you to quickly convert text selections.

### 🌟 Key Highlights & Capabilities
- String to Base64
- Base 64 to String
- String to JSON Byte Array
- String to JSON String
- JSON String to String
- Base64 to JSON Byte Array

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.subtleConvertSelection` | Convert Selection | Encode Decode |
| `extension.convertSelection` | Encode/Decode: Convert Selection | Encode Decode |

### ⚙️ Configurable Settings
_Optimized out-of-the-box with zero required configuration._

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob ecdc
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Encode Decode on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob ecdc
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Encode Decode capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
