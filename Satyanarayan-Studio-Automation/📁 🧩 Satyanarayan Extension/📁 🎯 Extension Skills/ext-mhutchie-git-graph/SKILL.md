---
name: ext-mhutchie-git-graph
description: View a Git Graph of your repository, and perform Git actions from the graph.
version: 1.30.0
type: extension_parity_skill
author: mhutchie
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Git Graph — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Git Graph, Diff & Commit Manager  
> 📦 **Extension ID**: `mhutchie.git-graph` (v1.30.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `mhutchie.git-graph` |
| **Display Name** | `Git Graph` |
| **Publisher** | `mhutchie` |
| **Version** | `v1.30.0` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob git` |

---

## 📖 What This Extension Does
View a Git Graph of your repository, and perform Git actions from the graph.

### 🌟 Key Highlights & Capabilities
- Git Graph View:
- Local & Remote Branches
- Local Refs: Heads, Tags & Remotes
- Uncommitted Changes
- Perform Git Actions (available by right clicking on a commit / branch / tag):
- Create, Checkout, Delete, Fetch, Merge, Pull, Push, Rebase, Rename & Reset Branches

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `git-graph.view` | View Git Graph (git log) | Git Graph |
| `git-graph.addGitRepository` | Add Git Repository... | Git Graph |
| `git-graph.clearAvatarCache` | Clear Avatar Cache | Git Graph |
| `git-graph.endAllWorkspaceCodeReviews` | End All Code Reviews in Workspace | Git Graph |
| `git-graph.endSpecificWorkspaceCodeReview` | End a specific Code Review in Workspace... | Git Graph |
| `git-graph.fetch` | Fetch from Remote(s) | Git Graph |
| `git-graph.removeGitRepository` | Remove Git Repository... | Git Graph |
| `git-graph.resumeWorkspaceCodeReview` | Resume a specific Code Review in Workspace... | Git Graph |

*(Plus 2 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `git-graph.commitDetailsView.autoCenter` | `boolean` | Automatically center the Commit Details View when it is opened |
| `git-graph.commitDetailsView.fileView.fileTree.compactFolders` | `boolean` | Render the File Tree in the Commit Details View in a compacted fo |
| `git-graph.commitDetailsView.fileView.type` | `string` | Sets the default type of File View used in the Commit Details Vie |
| `git-graph.commitDetailsView.location` | `string` | Specifies where the Commit Details View is rendered in the Git Gr |
| `git-graph.contextMenuActionsVisibility` | `object` | Customise which context menu actions are visible |
| `git-graph.customBranchGlobPatterns` | `array` | An array of Custom Branch Glob Patterns to be shown in the 'Branc |

*(Supports 110 total configurable settings in `.vscode/settings.json`)*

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
