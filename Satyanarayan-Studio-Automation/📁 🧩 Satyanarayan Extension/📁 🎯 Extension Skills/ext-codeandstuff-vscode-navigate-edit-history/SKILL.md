---
name: ext-codeandstuff-vscode-navigate-edit-history
description: Navigate your edit history with ease. Jump one step back with a keypress or view a list of all recent edits.
version: 1.6.3
type: extension_parity_skill
author: codeandstuff
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Edit History Bookmarks — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Edit History Bookmarks Headless Automation  
> 📦 **Extension ID**: `codeandstuff.vscode-navigate-edit-history` (v1.6.3)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `codeandstuff.vscode-navigate-edit-history` |
| **Display Name** | `Edit History Bookmarks` |
| **Publisher** | `codeandstuff` |
| **Version** | `v1.6.3` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob vscode-navig` |

---

## 📖 What This Extension Does
Navigate your edit history with ease. Jump one step back with a keypress or view a list of all recent edits.

### 🌟 Key Highlights & Capabilities
- Quick access back and forward between edits and marked locations
- Search edits across all files
- Persistent storage edit history
- Bookmarks with stack workflow pattern
- Remove, Create, Toggle edit/mark at location for quick back tracking
- Auto-move edits/marks to top of navigation stack (optional)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `navigateEditHistory.moveCursorToPreviousEdit` | Edits: Navigate back in edit history | Edit History Bookmarks |
| `navigateEditHistory.moveCursorToNextEdit` | Edits: Navigate forward in edit history | Edit History Bookmarks |
| `navigateEditHistory.moveCursorToPreviousEditInCurrentFile` | Edits: Navigate back in edit history in the current file | Edit History Bookmarks |
| `navigateEditHistory.moveCursorToNextEditInCurrentFile` | Edits: Navigate forward in edit history in the current file | Edit History Bookmarks |
| `navigateEditHistory.list` | Edits: List edit history in all files | Edit History Bookmarks |
| `navigateEditHistory.createEditAtCursor` | Edits: Create edit at cursor position (Moves edit to top of stack) | Edit History Bookmarks |
| `navigateEditHistory.removeEditAtCursor` | Edits: Remove any edits on the current line | Edit History Bookmarks |
| `navigateEditHistory.toggleEditAtCursor` | Edits: Toggle any edits on the current line | Edit History Bookmarks |

*(Plus 2 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `navigateEditHistory.maxHistorySize` | `number` | Maximum number of entries for the edits history |
| `navigateEditHistory.centerOnReveal` | `boolean` | When navigating to an edit outside the view, should we always put |
| `navigateEditHistory.groupEditsWithinLines` | `number` | Group edits if they are within a certain amount of lines from eac |
| `navigateEditHistory.logDebug` | `boolean` | Log a bunch of stuff to the console |
| `navigateEditHistory.topStackWhenQuickPickSelect` | `boolean` | Move edit to top of stack on quick pick select |
| `navigateEditHistory.topStackWhenMove` | `boolean` | Move edit to top of stack on cursor position change |

*(Supports 7 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-navig
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Edit History Bookmarks on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-navig
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Edit History Bookmarks capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
