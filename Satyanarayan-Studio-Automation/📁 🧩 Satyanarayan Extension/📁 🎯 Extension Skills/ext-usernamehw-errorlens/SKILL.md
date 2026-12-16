---
name: ext-usernamehw-errorlens
description: Improve highlighting of errors, warnings and other language diagnostics.
version: 3.30.0
type: extension_parity_skill
author: usernamehw
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Error Lens — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Autonomous Bug Hunter & AST Error Lens  
> 📦 **Extension ID**: `usernamehw.errorlens` (v3.30.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `usernamehw.errorlens` |
| **Display Name** | `Error Lens` |
| **Publisher** | `usernamehw` |
| **Version** | `v3.30.0` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob doctor` |

---

## 📖 What This Extension Does
Improve highlighting of errors, warnings and other language diagnostics.

### 🌟 Key Highlights & Capabilities
- Highlight lines containing diagnostics
- Append diagnostic as text to the end of the line
- Show icons in gutter
- Show message in status bar
- [Api for editor insets](https://github.com/microsoft/vscode/issues/85682)
- [Access theme's colors programmatically](https://github.com/microsoft/vscode/issues/32813)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `errorLens.toggle` | Toggle (Enable/Disable) Everything | Error Lens |
| `errorLens.toggleError` | Toggle Errors | Error Lens |
| `errorLens.toggleWarning` | Toggle Warnings | Error Lens |
| `errorLens.toggleInfo` | Toggle Info | Error Lens |
| `errorLens.toggleHint` | Toggle Hint | Error Lens |
| `errorLens.toggleInlineMessage` | Toggle Inline Message | Error Lens |
| `errorLens.searchForProblem` | Search for problem | Error Lens |
| `errorLens.selectProblem` | Select Problem | Error Lens |

*(Plus 9 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `errorLens.enabled` | `boolean` | Controls all decorations and features (except commands) |
| `errorLens.respectUpstreamEnabled` | `object` | When enabled - extension will take into account global VSCode set |
| `errorLens.enabledInMergeConflict` | `boolean` | Controls if decorations are shown if the editor has git merge con |
| `errorLens.fontFamily` | `string` | Font family of inline message |
| `errorLens.fontWeight` | `string` | Font weight of inline message |
| `errorLens.fontStyleItalic` | `boolean` | When enabled - shows inline message in italic font style |

*(Supports 77 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob doctor
```

### 💡 Mobile Execution Details
- **Headless Action**: Parses syntax AST trees across all .py, .json, and .tsv files, highlighting errors directly in terminal.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob doctor
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered before any video render or git commit to prevent runtime failures.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
