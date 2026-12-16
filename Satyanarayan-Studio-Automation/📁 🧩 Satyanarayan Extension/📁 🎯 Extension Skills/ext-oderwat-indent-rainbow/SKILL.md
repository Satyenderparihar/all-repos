---
name: ext-oderwat-indent-rainbow
description: Makes indentation easier to read
version: 8.3.1
type: extension_parity_skill
author: oderwat
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ indent-rainbow — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: indent-rainbow Headless Automation  
> 📦 **Extension ID**: `oderwat.indent-rainbow` (v8.3.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `oderwat.indent-rainbow` |
| **Display Name** | `indent-rainbow` |
| **Publisher** | `oderwat` |
| **Version** | `v8.3.1` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob indent-rainb` |

---

## 📖 What This Extension Does
Makes indentation easier to read

### 🌟 Key Highlights & Capabilities
- If you use this plugin a lot, please consider a donation:
- This extension colorizes the indentation in front of your text, alternating four different colors on each step. Some may find it helpful in writing code for Python, Nim, Yaml, and probably even filetypes that are not indentation dependent.
- Note: This will also work with vscode-web (github.dev) since version 8.0.0.
- ![Example](https://raw.githubusercontent.com/oderwat/vscode-indent-rainbow/master/assets/example.png)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
_Runs automatically as an inline background service with zero manual commands needed._

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `indentRainbow.includedLanguages` | `array` | For which languages indent-rainbow should be activated |
| `indentRainbow.excludedLanguages` | `array` | For which languages indent-rainbow should be deactivated |
| `indentRainbow.ignoreErrorLanguages` | `array` | For which languages indent-rainbow should skip indent error detec |
| `indentRainbow.updateDelay` | `integer` | The delay in ms until the editor gets updated |
| `indentRainbow.indentSetter` | `object` | Automatically change indent settings for languages (see README |
| `indentRainbow.errorColor` | `string` | Indent color for when there is an error in the indentation, for e |

*(Supports 12 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob indent-rainb
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for indent-rainbow on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob indent-rainb
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when indent-rainbow capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
