---
name: ext-aaron-bond-better-comments
description: Improve your code commenting by annotating with alert, informational, TODOs, and more!
version: 3.2.0
type: extension_parity_skill
author: aaron-bond
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Better Comments — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Better Comments Headless Automation  
> 📦 **Extension ID**: `aaron-bond.better-comments` (v3.2.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `aaron-bond.better-comments` |
| **Display Name** | `Better Comments` |
| **Publisher** | `aaron-bond` |
| **Version** | `v3.2.0` |
| **Categories** | `Formatters` |
| **Headless CLI Command** | `python studio.py mob better-comme` |

---

## 📖 What This Extension Does
Improve your code commenting by annotating with alert, informational, TODOs, and more!

### 🌟 Key Highlights & Capabilities
- Commented out code can also be styled to make it clear the code shouldn't be there
- Any other comment styles you'd like can be specified in the settings
- `tag` (required): the characters or word, such as `!` or `todo`. Case doesn't matter.
- `color` and `backgroundColor`: a hex colour such as `#FF2D00`, any other CSS colour such as `transparent` or `rgba(255, 0, 0, 0.5)`, or a colour from your theme, such as `{ "id": "editorError.foreground" }`. Hex colours get a colour picker in `settings.json`.
- `strikethrough`, `underline`, `bold` and `italic`: `true` or `false`.
- JavaScript React

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
_Runs automatically as an inline background service with zero manual commands needed._

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `better-comments.multilineComments` | `boolean` | Whether the multiline comment highlighter should be active |
| `better-comments.highlightPlainText` | `boolean` | Whether the plaintext comment highlighter should be active |
| `better-comments.tags` | `array` | Tags which are used to color the comments |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob better-comme
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Better Comments on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob better-comme
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Better Comments capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
