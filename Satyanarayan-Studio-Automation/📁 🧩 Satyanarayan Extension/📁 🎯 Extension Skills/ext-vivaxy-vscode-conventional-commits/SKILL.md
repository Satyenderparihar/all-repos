---
name: ext-vivaxy-vscode-conventional-commits
description: 💬Conventional Commits for VSCode.
version: 1.31.0
type: extension_parity_skill
author: vivaxy
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ %extension.name% — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Git Graph, Diff & Commit Manager  
> 📦 **Extension ID**: `vivaxy.vscode-conventional-commits` (v1.31.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `vivaxy.vscode-conventional-commits` |
| **Display Name** | `%extension.name%` |
| **Publisher** | `vivaxy` |
| **Version** | `v1.31.0` |
| **Categories** | `Snippets, SCM Providers` |
| **Headless CLI Command** | `python studio.py mob git` |

---

## 📖 What This Extension Does
💬Conventional Commits for VSCode.

### 🌟 Key Highlights & Capabilities
- Support auto commit and push after typing messages. See
- Support project level scope management.
- Support [gitmojis](https://gitmoji.carloscuesta.me/).
- Support VSCode workspaces.
- Support tags for adding metadata (e.g., `[release]`) to commit headers.
- [x] `body-full-stop`

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.conventionalCommits` | %extension.name% | %extension.name% |
| `extension.conventionalCommits.resetGlobalState` | %extension.commands.resetGlobalState% | %extension.name% |
| `extension.conventionalCommits.showNewVersionNotes` | %extension.commands.showNewVersionNotes% | %extension.name% |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `conventionalCommits.autoCommit` | `boolean` | %extension |
| `conventionalCommits.storeScopesGlobally` | `boolean` | %extension |
| `conventionalCommits.storeTagsGlobally` | `boolean` | %extension |
| `conventionalCommits.silentAutoCommit` | `boolean` | %extension |
| `conventionalCommits.emojiFormat` | `string` | %extension |
| `conventionalCommits.gitmoji` | `boolean` | %extension |

*(Supports 17 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob git
```

### 💡 Mobile Execution Details
- **Headless Action**: Shows git branch status, working tree changes, recent graph commits, and conventional commit helpers.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob git
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when reviewing repository changes or preparing clean commits.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
