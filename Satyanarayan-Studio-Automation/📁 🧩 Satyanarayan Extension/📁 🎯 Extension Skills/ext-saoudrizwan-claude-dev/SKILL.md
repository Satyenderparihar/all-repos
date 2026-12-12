---
name: ext-saoudrizwan-claude-dev
description: Autonomous coding agent right in your IDE, capable of creating/editing files, running commands, using the browser, and more with your permission every step of the way.
version: 4.1.26
type: extension_parity_skill
author: saoudrizwan
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Cline — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Autonomous Lead AI Coding Agent  
> 📦 **Extension ID**: `saoudrizwan.claude-dev` (v4.1.26)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `saoudrizwan.claude-dev` |
| **Display Name** | `Cline` |
| **Publisher** | `saoudrizwan` |
| **Version** | `v4.1.26` |
| **Categories** | `AI, Chat, Programming Languages, Education, Snippets, Testing` |
| **Headless CLI Command** | `python studio.py mob agent cline` |

---

## 📖 What This Extension Does
Autonomous coding agent right in your IDE, capable of creating/editing files, running commands, using the browser, and more with your permission every step of the way.

### 🌟 Key Highlights & Capabilities
- Create and edit files + monitor linter/compiler errors along the way, letting him proactively fix issues like missing imports and syntax errors on his own.
- Execute commands directly in your terminal and monitor their output as he works, letting him e.g., react to dev server issues after editing a file.
- For web development tasks, Cline can launch the site in a headless browser, click, type, scroll, and capture screenshots + console logs, allowing him to fix runtime errors and visual bugs.
- "add a tool that fetches Jira tickets": Retrieve ticket ACs and put Cline to work
- "add a tool that manages AWS EC2s": Check server metrics and scale instances up or down
- "add a tool that pulls the latest PagerDuty incidents": Fetch details and ask Cline to fix bugs

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `cline.plusButtonClicked` | New Task | Cline |
| `cline.mcpButtonClicked` | MCP Servers | Cline |
| `cline.marketplaceButtonClicked` | Customize | Cline |
| `cline.historyButtonClicked` | History | Cline |
| `cline.accountButtonClicked` | Account | Cline |
| `cline.settingsButtonClicked` | Settings | Cline |
| `cline.dev.createTestTasks` | Create Test Tasks | Cline |
| `cline.dev.expireMcpOAuthTokens` | Expire MCP OAuth Tokens (for testing) | Cline |

*(Plus 11 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
_Optimized out-of-the-box with zero required configuration._

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob agent cline
```

### 💡 Mobile Execution Details
- **Headless Action**: Runs autonomous background agent tasks for creating, debugging, and refactoring project files without GUI.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob agent cline --task 'Audit LINES.tsv and fix empty cues'
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when multi-step automated development or file refactoring is requested in headless mode.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
