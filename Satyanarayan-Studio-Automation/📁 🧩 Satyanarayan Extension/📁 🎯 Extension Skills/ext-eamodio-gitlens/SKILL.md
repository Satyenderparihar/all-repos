---
name: ext-eamodio-gitlens
description: %gitlens.description%
version: 19.5.0
type: extension_parity_skill
author: eamodio
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ %gitlens.displayName% — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Git Graph, Diff & Commit Manager  
> 📦 **Extension ID**: `eamodio.gitlens` (v19.5.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `eamodio.gitlens` |
| **Display Name** | `%gitlens.displayName%` |
| **Publisher** | `eamodio` |
| **Version** | `v19.5.0` |
| **Categories** | `Other, SCM Providers` |
| **Headless CLI Command** | `python studio.py mob git` |

---

## 📖 What This Extension Does
%gitlens.description%

### 🌟 Key Highlights & Capabilities
- Live state on every row** &mdash; ahead/behind, unpushed, unpulled, change size, and lanes you can fold away.
- Your uncommitted work, in the history** &mdash; a row per worktree. Stage, commit, stash, or send it to _Compose Commits_.
- Act from the row** &mdash; branch, merge, rebase, cherry-pick, revert, stash, push, pull, open a pull request.
- Details in place** &mdash; commits, branches, stashes, pull requests, comparisons. They stack as sheets; `Esc` backs out.
- The whole repo in the side bar** &mdash; Overview, Agents, Pull Requests, Worktrees, Branches, Remotes, Stashes, Tags. Click one to scope the graph.
- Search that speaks Git** &mdash; `message:`, `author:`, `file:`, `change:`, or just describe what you're after.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `gitlens.addAuthors` | %command.gitlens.addAuthors.title% | %command.category% |
| `gitlens.addToGitignore:commitDetails` | %command.gitlens.addToGitignore:commitDetails.title% | %gitlens.displayName% |
| `gitlens.addToGitignore:graphDetails` | %command.gitlens.addToGitignore:graphDetails.title% | %gitlens.displayName% |
| `gitlens.addToGitignore.multi:commitDetails` | %command.gitlens.addToGitignore.multi:commitDetails.title% | %gitlens.displayName% |
| `gitlens.addToGitignore.multi:graphDetails` | %command.gitlens.addToGitignore.multi:graphDetails.title% | %gitlens.displayName% |
| `gitlens.agents.allowPermission` | %command.gitlens.agents.allowPermission.title% | %gitlens.displayName% |
| `gitlens.agents.alwaysAllowPermission` | %command.gitlens.agents.alwaysAllowPermission.title% | %gitlens.displayName% |
| `gitlens.agents.approvePlan` | %command.gitlens.agents.approvePlan.title% | %gitlens.displayName% |

*(Plus 1164 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `gitlens.currentLine.enabled` | `boolean` | %config |
| `gitlens.currentLine.pullRequests.enabled` | `boolean` | %config |
| `gitlens.currentLine.format` | `string` | %config |
| `gitlens.currentLine.uncommittedChangesFormat` | `string` | %config |
| `gitlens.currentLine.fontFamily` | `string` | %config |
| `gitlens.currentLine.fontSize` | `number` | %config |

*(Supports 468 total configurable settings in `.vscode/settings.json`)*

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
