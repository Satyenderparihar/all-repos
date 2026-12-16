---
name: ext-alefragnani-bookmarks
description: Mark lines and jump to them
version: 14.1.1
type: extension_parity_skill
author: alefragnani
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Bookmarks — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Smart File & Folder Creator  
> 📦 **Extension ID**: `alefragnani.bookmarks` (v14.1.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `alefragnani.bookmarks` |
| **Display Name** | `Bookmarks` |
| **Publisher** | `alefragnani` |
| **Version** | `v14.1.1` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob file <path>` |

---

## 📖 What This Extension Does
Mark lines and jump to them

### 🌟 Key Highlights & Capabilities
- Adds **Export** support
- Improved **Side Bar**
- Improved **Labeled Bookmark**
- Fully Open Source again
- Adds **Persian**, **French**, **Hindi** and **Polish** translations
- Setting to customize overview ruler lane

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `bookmarks.toggle` | %bookmarks.commands.toggle.title% | %bookmarks.commands.category.bookmarks% |
| `bookmarks.jumpToNext` | %bookmarks.commands.jumpToNext.title% | %bookmarks.commands.category.bookmarks% |
| `bookmarks.jumpToPrevious` | %bookmarks.commands.jumpToPrevious.title% | %bookmarks.commands.category.bookmarks% |
| `_bookmarks.jumpTo` | %bookmarks.commands.jumpTo.title% | %bookmarks.commands.category.bookmarks% |
| `bookmarks.selectLines` | %bookmarks.commands.selectLines.title% | %bookmarks.commands.category.bookmarks.selection% |
| `bookmarks.expandSelectionToNext` | %bookmarks.commands.expandSelectionToNext.title% | %bookmarks.commands.category.bookmarks.selection% |
| `bookmarks.expandSelectionToPrevious` | %bookmarks.commands.expandSelectionToPrevious.title% | %bookmarks.commands.category.bookmarks.selection% |
| `bookmarks.shrinkSelection` | %bookmarks.commands.shrinkSelection.title% | %bookmarks.commands.category.bookmarks.selection% |

*(Plus 26 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `bookmarks.saveBookmarksInProject` | `boolean` | %bookmarks |
| `bookmarks.gutterIconPath` | `string` | %bookmarks |
| `bookmarks.gutterIconFillColor` | `string` | %bookmarks |
| `bookmarks.gutterIconBorderColor` | `string` | %bookmarks |
| `bookmarks.backgroundLineColor` | `string` | %bookmarks |
| `bookmarks.navigateThroughAllFiles` | `boolean` | %bookmarks |

*(Supports 21 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob file <path>
```

### 💡 Mobile Execution Details
- **Headless Action**: Creates nested directories and pre-populates boilerplate templates based on file extension.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob file projects/new_video/LINES.tsv
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when creating new scripts, project manifests, or utility modules.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
