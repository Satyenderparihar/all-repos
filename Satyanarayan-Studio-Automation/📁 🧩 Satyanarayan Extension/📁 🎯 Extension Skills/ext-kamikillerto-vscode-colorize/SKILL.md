---
name: ext-kamikillerto-vscode-colorize
description: A vscode extension to help visualize css colors in files.
version: 0.17.1
type: extension_parity_skill
author: kamikillerto
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ colorize — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: colorize Headless Automation  
> 📦 **Extension ID**: `kamikillerto.vscode-colorize` (v0.17.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `kamikillerto.vscode-colorize` |
| **Display Name** | `colorize` |
| **Publisher** | `kamikillerto` |
| **Version** | `v0.17.1` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob vscode-color` |

---

## 📖 What This Extension Does
A vscode extension to help visualize css colors in files.

### 🌟 Key Highlights & Capabilities
- Generate colored background for
- preprocessor variables
- hsl/hsla colors
- cross browsers colors (_red, blue, green..._)
- css hexa color
- rgb/rgba color

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
_Runs automatically as an inline background service with zero manual commands needed._

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `colorize.languages` | `array` | Configure a list of languages that should be colorized |
| `colorize.include` | `array` | Configure glob patterns for including files and folders |
| `colorize.exclude` | `array` | Configure glob patterns for excluding files and folders |
| `colorize.hide_current_line_decorations` | `boolean` | Hide colors for the current line |
| `colorize.colorized_variables` | `array` | You can specified the type of variables that should be colorized  |
| `colorize.decoration_type` | `string` | Configuration option |

*(Supports 9 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-color
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for colorize on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-color
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when colorize capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
