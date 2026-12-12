---
name: ext-formulahendry-auto-close-tag
description: Automatically add HTML/XML close tag, same as Visual Studio IDE or Sublime Text
version: 0.5.15
type: extension_parity_skill
author: formulahendry
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Auto Close Tag — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Auto Close Tag Headless Automation  
> 📦 **Extension ID**: `formulahendry.auto-close-tag` (v0.5.15)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `formulahendry.auto-close-tag` |
| **Display Name** | `Auto Close Tag` |
| **Publisher** | `formulahendry` |
| **Version** | `v0.5.15` |
| **Categories** | `Other, Programming Languages` |
| **Headless CLI Command** | `python studio.py mob auto-close-t` |

---

## 📖 What This Extension Does
Automatically add HTML/XML close tag, same as Visual Studio IDE or Sublime Text

### 🌟 Key Highlights & Capabilities
- Automatically add closing tag when you type in the closing bracket of the opening tag
- After closing tag is inserted, the cursor is between the opening and closing tag
- Set the tag list that would not be auto closed
- Automatically close self-closing tag
- Support auto close tag as Sublime Text 3
- Use Keyboard Shortcut or Command Palette to add close tag manually

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `auto-close-tag.closeTag` | Close Tag | Auto Close Tag |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `auto-close-tag.activationOnLanguage` | `array` | Set the languages that the extension will be activated |
| `auto-close-tag.disableOnLanguage` | `array` | Set the languages where the extension will be disabled |
| `auto-close-tag.excludedTags` | `array` | Set the tag list that would not be auto closed |
| `auto-close-tag.SublimeText3Mode` | `boolean` | Auto close tag when </ is typed, same as Sublime Text 3 |
| `auto-close-tag.enableAutoCloseTag` | `boolean` | Whether to insert close tag automatically |
| `auto-close-tag.enableAutoCloseSelfClosingTag` | `boolean` | Whether to close self-closing tag automatically |

*(Supports 8 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob auto-close-t
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Auto Close Tag on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob auto-close-t
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Auto Close Tag capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
