---
name: ext-shardulm94-trailing-spaces
description: Highlight trailing spaces and delete them in a flash!
version: 0.4.4
type: extension_parity_skill
author: shardulm94
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Trailing Spaces — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Universal Code Formatter & Space Purger  
> 📦 **Extension ID**: `shardulm94.trailing-spaces` (v0.4.4)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `shardulm94.trailing-spaces` |
| **Display Name** | `Trailing Spaces` |
| **Publisher** | `shardulm94` |
| **Version** | `v0.4.4` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob format` |

---

## 📖 What This Extension Does
Highlight trailing spaces and delete them in a flash!

### 🌟 Key Highlights & Capabilities
- [Synopsis](#synopsis)
- [Installation](#installation)
- [Usage](#usage)
- [Delete](#delete)
- [Delete - Modified Lines Only](#delete---modified-lines-only)
- [Highlight](#highlight)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `trailing-spaces.deleteTrailingSpaces` | Delete | Trailing Spaces |
| `trailing-spaces.deleteTrailingSpacesModifiedLinesOnly` | Delete - Modified Lines Only | Trailing Spaces |
| `trailing-spaces.highlightTrailingSpaces` | Highlight | Trailing Spaces |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `trailing-spaces.logLevel` | `string` | Controls the verbosity of logging |
| `trailing-spaces.includeEmptyLines` | `boolean` | By default, empty lines are cleared as well when calling the dele |
| `trailing-spaces.highlightCurrentLine` | `boolean` | By default, the lines being currently edited (i |
| `trailing-spaces.regexp` | `string` | By default, only simple spaces and tabs are matched as "trailing  |
| `trailing-spaces.liveMatching` | `boolean` | By default, Trailing Spaces is "live" |
| `trailing-spaces.deleteModifiedLinesOnly` | `boolean` | By default, trailing spaces are deleted within the whole document |

*(Supports 12 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob format
```

### 💡 Mobile Execution Details
- **Headless Action**: Auto-fixes PEP8 syntax, normalizes JSON indentation (2-space), and purges invisible trailing spaces.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob format
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered automatically on file save or before pushing to Git remote.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
