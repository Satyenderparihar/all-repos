---
name: ext-ziyasal-vscode-open-in-github
description: Jump to a source code line in Github, Bitbucket, Gitlab, VisualStudio.com !
version: 1.3.6
type: extension_parity_skill
author: ziyasal
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Open in GitHub, Bitbucket, Gitlab, VisualStudio.com ! — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Open in GitHub, Bitbucket, Gitlab, VisualStudio.com ! Headless Automation  
> 📦 **Extension ID**: `ziyasal.vscode-open-in-github` (v1.3.6)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ziyasal.vscode-open-in-github` |
| **Display Name** | `Open in GitHub, Bitbucket, Gitlab, VisualStudio.com !` |
| **Publisher** | `ziyasal` |
| **Version** | `v1.3.6` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob vscode-open-` |

---

## 📖 What This Extension Does
Jump to a source code line in Github, Bitbucket, Gitlab, VisualStudio.com !

### 🌟 Key Highlights & Capabilities
- ![vscode-open-in-github](https://github.com/ziyasal/vscode-open-in-github/raw/master/images/icon_200.png?raw=true "Open in GitHub / Bitbucket / visualstudio.com")
- **Supports :** GitHub, Bitbucket, Visualstudio.com and GitLab
- > Extension for Visual Studio Code which can be used to jump to a source code line in Github, Bitbucket, Visualstudio.com and GitLab
- **Tested with VsCode 0.10.1**

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.openInGitHub` | Open in GitHub | Open in GitHub, Bitbucket, Gitlab, VisualStudio.com ! |
| `extension.copyGitHubLinkToClipboard` | Copy GitHub link to clipboard | Open in GitHub, Bitbucket, Gitlab, VisualStudio.com ! |
| `extension.openPrGitProvider` | Open Pull Request | Open in GitHub, Bitbucket, Gitlab, VisualStudio.com ! |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `openInGitHub.gitHubDomain` | `['string']` | Configure a custom Github domain |
| `openInGitHub.requireSelectionForLines` | `boolean` | If enabled, the copied or opened URL won't include line number(s) |
| `openInGitHub.useCommitSHAInURL` | `boolean` | If enabled, use commit SHA instead of branch |
| `openInGitHub.providerType` | `string` | Specify the provider type in Custom Site |
| `openInGitHub.providerProtocol` | `string` | Specify the provider protocol for custom sites or Github enterpri |
| `openInGitHub.defaultPullRequestBranch` | `string` | Specify the default destination branch for pull requests |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-open-
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Open in GitHub, Bitbucket, Gitlab, VisualStudio.com ! on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-open-
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Open in GitHub, Bitbucket, Gitlab, VisualStudio.com ! capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
