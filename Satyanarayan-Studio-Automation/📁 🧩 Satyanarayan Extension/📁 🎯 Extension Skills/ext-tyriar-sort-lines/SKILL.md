---
name: ext-tyriar-sort-lines
description: Sorts lines of text
version: 1.12.0
type: extension_parity_skill
author: Tyriar
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Sort lines — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Text Sorter & Duplicate Line Purger  
> 📦 **Extension ID**: `tyriar.sort-lines` (v1.12.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `tyriar.sort-lines` |
| **Display Name** | `Sort lines` |
| **Publisher** | `Tyriar` |
| **Version** | `v1.12.0` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob sort <file> [--reverse] [--unique]` |

---

## 📖 What This Extension Does
Sorts lines of text

### 🌟 Key Highlights & Capabilities
- Sort lines of text in Visual Studio Code. The following types of sorting are supported:
- | Command | Title | Comments
- | sortLines.sortLines | Sort lines (ascending, case sensitive) | Keybound to F9\*
- | sortLines.sortLinesCaseInsensitive | Sort lines (ascending, case insensitive) |

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `sortLines.sortLines` | Sort lines (ascending, case sensitive) | Sort lines |
| `sortLines.sortLinesCaseInsensitive` | Sort lines (ascending, case insensitive) | Sort lines |
| `sortLines.sortLinesCaseInsensitiveUnique` | Sort lines (unique ascending, case insensitive) | Sort lines |
| `sortLines.sortLinesReverse` | Sort lines (descending, case sensitive) | Sort lines |
| `sortLines.sortLinesLineLength` | Sort lines (line length ascending) | Sort lines |
| `sortLines.sortLinesLineLengthReverse` | Sort lines (line length descending) | Sort lines |
| `sortLines.sortLinesVariableLength` | Sort lines (variable length ascending) | Sort lines |
| `sortLines.sortLinesVariableLengthReverse` | Sort lines (variable length descending) | Sort lines |

*(Plus 6 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `sortLines.filterBlankLines` | `boolean` | Filter out blank (empty or whitespace-only) lines |
| `sortLines.ignoreUnselectedLastLine` | `boolean` | Ignore unselected last line |
| `sortLines.sortEntireFile` | `boolean` | Sort entire file if no selection is active |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob sort <file> [--reverse] [--unique]
```

### 💡 Mobile Execution Details
- **Headless Action**: Sorts lines alphabetically or naturally, with optional unique deduplication.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob sort LINES.tsv --unique
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when reorganizing cues, tags, keyword banks, or shot lists.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
