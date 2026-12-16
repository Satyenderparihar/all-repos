---
name: ext-phind-phind
description: AI answers using your codebase context.
version: 0.25.4
type: extension_parity_skill
author: phind
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Phind.com - Chat with your Codebase — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Lightning AI Search & Web Documentation Agent  
> 📦 **Extension ID**: `phind.phind` (v0.25.4)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `phind.phind` |
| **Display Name** | `Phind.com - Chat with your Codebase` |
| **Publisher** | `phind` |
| **Version** | `v0.25.4` |
| **Categories** | `Machine Learning, Programming Languages` |
| **Headless CLI Command** | `python studio.py mob search <query>` |

---

## 📖 What This Extension Does
AI answers using your codebase context.

### 🌟 Key Highlights & Capabilities
- Use the input box at the bottom to ask questions. Phind will automatically use your codebase to answer.
- Type `@` to use specific files/code in your query.
- `@web_search` to use the internet with your query.
- Press `Ctrl/Cmd + I` to start a new chat with your current selection.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `phind.searchTerminalOutput` | Search Terminal Output | phind |
| `phind.searchSelection` | Include selection in current Phind chat | phind |
| `phind.newSearchSelection` | Start a new Phind chat with selection | phind |
| `phind.rewriteCode` | Rewrite code selection using Phind | phind |
| `phind.searchCodeAction` | Ask Phind about Code Action | phind |
| `phind.acceptCodeChanges` | Accept Phind Code Changes | phind |
| `phind.rejectCodeChanges` | Reject Phind Code Changes | phind |
| `phind.partialAcceptCodeChanges` | Partial accept Phind Code Changes | phind |

*(Plus 3 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
_Optimized out-of-the-box with zero required configuration._

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob search <query>
```

### 💡 Mobile Execution Details
- **Headless Action**: Searches codebase and technical documentation instantly from terminal without opening a browser.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob search 'Cartesia sonic-3.6 voices'
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when documentation lookups or fast search queries are needed in mobile CLI.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
