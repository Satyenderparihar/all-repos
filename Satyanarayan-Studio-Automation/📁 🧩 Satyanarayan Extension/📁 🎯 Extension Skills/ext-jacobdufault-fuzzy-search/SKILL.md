---
name: ext-jacobdufault-fuzzy-search
description: Fuzzy search
version: 0.0.3
type: extension_parity_skill
author: jacobdufault
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ fuzzy-search — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Fuzzy Text & Codebase Search Engine  
> 📦 **Extension ID**: `jacobdufault.fuzzy-search` (v0.0.3)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `jacobdufault.fuzzy-search` |
| **Display Name** | `fuzzy-search` |
| **Publisher** | `jacobdufault` |
| **Version** | `v0.0.3` |
| **Categories** | `Development Tools` |
| **Headless CLI Command** | `python studio.py mob search <term>` |

---

## 📖 What This Extension Does
Fuzzy search

### 🌟 Key Highlights & Capabilities
- Provides a fuzzy search using the quick pick window of the current text
- Bind `fuzzySearch.activeTextEditor` to a keyboard shortcut to use the search

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `fuzzySearch.activeTextEditor` | Fuzzy outline | Search |
| `fuzzySearch.activeTextEditorWithCurrentSelection` | Fuzzy outline with current selection | Search |

### ⚙️ Configurable Settings
_Optimized out-of-the-box with zero required configuration._

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob search <term>
```

### 💡 Mobile Execution Details
- **Headless Action**: Performs fast case-insensitive keyword searches across all .py, .json, .tsv, and .md files.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob search 'vignette'
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when searching for asset names, functions, or configuration values.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
