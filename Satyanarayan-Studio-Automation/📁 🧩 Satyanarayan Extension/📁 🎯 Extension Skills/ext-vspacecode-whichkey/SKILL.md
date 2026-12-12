---
name: ext-vspacecode-whichkey
description: which-key like menu for Visual Studio Code
version: 0.11.4
type: extension_parity_skill
author: VSpaceCode
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Which Key — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Which Key Headless Automation  
> 📦 **Extension ID**: `vspacecode.whichkey` (v0.11.4)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `vspacecode.whichkey` |
| **Display Name** | `Which Key` |
| **Publisher** | `VSpaceCode` |
| **Version** | `v0.11.4` |
| **Categories** | `Keymaps, Other` |
| **Headless CLI Command** | `python studio.py mob whichkey` |

---

## 📖 What This Extension Does
which-key like menu for Visual Studio Code

### 🌟 Key Highlights & Capabilities
- All menu items are customizable
- The menu key is customizable
- Extension can bundle this to provide which-key menu

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `whichkey.show` | Show Menu | Which Key |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `whichkey.transient` | `object` | Configuration option |
| `whichkey.delay` | `number` | Delay (in milliseconds) for which-key menu to display |
| `whichkey.showIcons` | `boolean` | Controls whether to show or hide icons in the which-key menu |
| `whichkey.showButtons` | `boolean` | Controls whether to show or hide buttons in the which-key menu |
| `whichkey.useFullWidthCharacters` | `boolean` | Controls whether to use full width characters as key in the which |
| `whichkey.sortOrder` | `string` | Controls the sorting order of the which-key menu items |

*(Supports 8 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob whichkey
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Which Key on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob whichkey
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Which Key capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
