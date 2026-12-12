---
name: ext-github-vscode-pull-request-github
description: %description%
version: 0.126.0
type: extension_parity_skill
author: GitHub
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ %displayName% — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Git Graph, Diff & Commit Manager  
> 📦 **Extension ID**: `github.vscode-pull-request-github` (v0.126.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `github.vscode-pull-request-github` |
| **Display Name** | `%displayName%` |
| **Publisher** | `GitHub` |
| **Version** | `v0.126.0` |
| **Categories** | `Other, AI, Chat` |
| **Headless CLI Command** | `python studio.py mob git` |

---

## 📖 What This Extension Does
%description%

### 🌟 Key Highlights & Capabilities
- Authenticating and connecting VS Code to GitHub and GitHub Enterprise.
- Listing and browsing PRs from within VS Code.
- Reviewing PRs from within VS Code with in-editor commenting.
- Validating PRs from within VS Code with easy checkouts.
- Terminal integration that enables UI and CLIs to co-exist.
- Listing and browsing issues from within VS Code.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `githubpr.remoteAgent` | %command.githubpr.remoteAgent.title% | %displayName% |
| `github.api.preloadPullRequest` | Preload Pull Request | %command.pull.request.category% |
| `pr.create` | %command.pr.create.title% | %command.pull.request.category% |
| `pr.pushAndCreate` | %command.pr.create.title% | %command.pull.request.category% |
| `pr.pick` | %command.pr.pick.title% | %command.pull.request.category% |
| `pr.openChanges` | %command.pr.openChanges.title% | %command.pull.request.category% |
| `pr.pickOnVscodeDev` | %command.pr.pickOnVscodeDev.title% | %command.pull.request.category% |
| `pr.pickOnCodespaces` | %command.pr.pickOnCodespaces.title% | %command.pull.request.category% |

*(Plus 163 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `githubPullRequests.pullRequestTitle` | `string` | The title used when creating pull requests |
| `githubPullRequests.pullRequestDescription` | `string` | %githubPullRequests |
| `githubPullRequests.defaultCreateOption` | `string` | %githubPullRequests |
| `githubPullRequests.createDraft` | `boolean` | %githubPullRequests |
| `githubPullRequests.logLevel` | `string` | %githubPullRequests |
| `githubPullRequests.branchListTimeout` | `number` | %githubPullRequests |

*(Supports 67 total configurable settings in `.vscode/settings.json`)*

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
