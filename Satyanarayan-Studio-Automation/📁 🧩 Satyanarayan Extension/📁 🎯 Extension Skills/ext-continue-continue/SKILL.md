---
name: ext-continue-continue
description: The leading open-source AI code agent
version: 2.0.0
type: extension_parity_skill
author: Continue
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Continue - open-source AI code agent — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Codebase-Aware Contextual AI Agent  
> 📦 **Extension ID**: `continue.continue` (v2.0.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `continue.continue` |
| **Display Name** | `Continue - open-source AI code agent` |
| **Publisher** | `Continue` |
| **Version** | `v2.0.0` |
| **Categories** | `AI, Chat, Programming Languages, Education, Machine Learning, Snippets` |
| **Headless CLI Command** | `python studio.py mob agent continue` |

---

## 📖 What This Extension Does
The leading open-source AI code agent

### 🌟 Key Highlights & Capabilities
- ![Continue logo](https://github.com/continuedev/continue/raw/HEAD/media/readme.png)
- **[Source-controlled AI checks, enforceable in CI](https://docs.continue.dev)**
- [Agent](https://docs.continue.dev/ide-extensions/agent/quick-start) to work on development tasks together with AI
- ![agent](https://github.com/continuedev/continue/raw/HEAD/docs/images/agent.gif)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `continue.applyCodeFromChat` | Apply code from chat | Continue |
| `continue.acceptDiff` | Accept Diff | Continue |
| `continue.rejectDiff` | Reject Diff | Continue |
| `continue.acceptVerticalDiffBlock` | Accept Vertical Diff Block | Continue |
| `continue.rejectVerticalDiffBlock` | Reject Vertical Diff Block | Continue |
| `continue.focusEdit` | Add to Edit | Continue |
| `continue.focusContinueInput` | Add Highlighted Code to Context and Clear Chat | Continue |
| `continue.focusContinueInputWithoutClear` | Add to Chat | Continue |

*(Plus 30 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `continue.telemetryEnabled` | `boolean` | Continue collects anonymous usage data, cleaned of PII, to help u |
| `continue.showInlineTip` | `boolean` | Show inline suggestion to use the Continue keyboard shortcuts (e |
| `continue.disableQuickFix` | `boolean` | Disable the quick fix feature |
| `continue.enableQuickActions` | `boolean` | Enable the experimental Quick Actions feature |
| `continue.enableTabAutocomplete` | `boolean` | Enable Continue's tab autocomplete feature |
| `continue.enableNextEdit` | `boolean` | Enable Continue's next edit feature |

*(Supports 12 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob agent continue
```

### 💡 Mobile Execution Details
- **Headless Action**: Reads entire repository context and applies targeted code completions or refactors directly into target files.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob agent continue --prompt 'Add error handling to voice synthesis'
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when code modifications require broad multi-file understanding.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
