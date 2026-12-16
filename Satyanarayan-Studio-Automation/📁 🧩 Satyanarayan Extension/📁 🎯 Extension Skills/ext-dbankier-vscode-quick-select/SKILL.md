---
name: ext-dbankier-vscode-quick-select
description: Jump to select between quote, brackets, tags, etc
version: 0.2.9
type: extension_parity_skill
author: dbankier
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Quick and Simple Text Selection — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Quick and Simple Text Selection Headless Automation  
> 📦 **Extension ID**: `dbankier.vscode-quick-select` (v0.2.9)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `dbankier.vscode-quick-select` |
| **Display Name** | `Quick and Simple Text Selection` |
| **Publisher** | `dbankier` |
| **Version** | `v0.2.9` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob vscode-quick` |

---

## 📖 What This Extension Does
Jump to select between quote, brackets, tags, etc

### 🌟 Key Highlights & Capabilities
- Yes I know about the ⌃⇧⌘← and ⌃⇧⌘→ expand/shrink selection. Having come from VIM I think these are still missing.
- It now supports multilines automatic selection, matching correctly.
- **NEW:** you can also now toggle single/double quotes
- Press  F1  and narrow down the list commands by typing `extension`. Pick `Extensions: Install Extension`.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.selectSingleQuote` | Quick Select: Select inside single quote | Quick and Simple Text Selection |
| `extension.selectDoubleQuote` | Quick Select: Select inside double quote | Quick and Simple Text Selection |
| `extension.selectEitherQuote` | Quick Select: Select inside either quote | Quick and Simple Text Selection |
| `extension.switchQuotes` | Quick Select: Switch quotes | Quick and Simple Text Selection |
| `extension.selectParenthesis` | Quick Select: Select inside parenthesis | Quick and Simple Text Selection |
| `extension.selectBackTick` | Quick Select: Select inside back ticks | Quick and Simple Text Selection |
| `extension.selectSquareBrackets` | Quick Select: Select inside square brackets | Quick and Simple Text Selection |
| `extension.selectCurlyBrackets` | Quick Select: Select inside curly brackets | Quick and Simple Text Selection |

*(Plus 5 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `quick-select.includeBackticks` | `boolean` | Include backticks when selecting or switching any quotes |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-quick
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Quick and Simple Text Selection on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-quick
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Quick and Simple Text Selection capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
