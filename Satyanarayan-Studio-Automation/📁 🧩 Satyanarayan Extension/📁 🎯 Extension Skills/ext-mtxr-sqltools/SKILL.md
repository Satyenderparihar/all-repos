---
name: ext-mtxr-sqltools
description: Connecting users to many of the most commonly used databases. Welcome to database management done right.
version: 0.28.6
type: extension_parity_skill
author: mtxr
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ SQLTools — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: SQLTools Headless Automation  
> 📦 **Extension ID**: `mtxr.sqltools` (v0.28.6)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `mtxr.sqltools` |
| **Display Name** | `SQLTools` |
| **Publisher** | `mtxr` |
| **Version** | `v0.28.6` |
| **Categories** | `Programming Languages, Snippets, Formatters, Other` |
| **Headless CLI Command** | `python studio.py mob sqltools` |

---

## 📖 What This Extension Does
Connecting users to many of the most commonly used databases. Welcome to database management done right.

### 🌟 Key Highlights & Capabilities
- Beautifier and formatter for SQL code
- Query runner, history and bookmarks
- Connection explorer
- Generator for INSERT queries
- Pluggable driver architecture
- Click the Extensions view (in the left bar), then search for `@tag:sqltools-driver`.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `sqltools.selectConnection` | Connect | SQLTools |
| `sqltools.closeConnection` | Disconnect | SQLTools |
| `sqltools.bookmarkSelection` | Bookmark Selected Query | SQLTools Bookmarks |
| `sqltools.clearBookmarks` | Clear | SQLTools Bookmarks |
| `sqltools.deleteBookmark` | Delete | SQLTools Bookmarks |
| `sqltools.editBookmark` | Edit | SQLTools Bookmarks |
| `sqltools.runFromBookmarks` | Run | SQLTools Bookmarks |
| `sqltools.runFromHistory` | Run | SQLTools History |

*(Plus 27 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `sqltools.disableReleaseNotifications` | `boolean` | Disable new release notifications |
| `sqltools.autoConnectTo` | `['string', 'array']` | Name(s) of the connection(s) to auto connect on start |
| `sqltools.showStatusbar` | `boolean` | Toggle statusbar item visibility |
| `sqltools.disableChordKeybindings` | `boolean` | SQLTools' default chord keybindings begin with `Ctrl/Cmd+E` and t |
| `sqltools.historySize` | `number` | Number of queries to keep in History |
| `sqltools.completionLanguages` | `array` | Languages with SQL completion enabled |

*(Supports 37 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob sqltools
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for SQLTools on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob sqltools
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when SQLTools capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
