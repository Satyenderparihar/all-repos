---
name: ext-kahole-magit
description: Magit for Visual Studio Code
version: 0.6.70
type: extension_parity_skill
author: kahole
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ edamagit — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Git Graph, Diff & Commit Manager  
> 📦 **Extension ID**: `kahole.magit` (v0.6.70)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `kahole.magit` |
| **Display Name** | `edamagit` |
| **Publisher** | `kahole` |
| **Version** | `v0.6.70` |
| **Categories** | `SCM Providers, Other` |
| **Headless CLI Command** | `python studio.py mob git` |

---

## 📖 What This Extension Does
Magit for Visual Studio Code

### 🌟 Key Highlights & Capabilities
- `Forge-enabled`: Enable Forge functionality (show pull requests, issues, etc from e.g. Github)
- `Display-buffer-function`: Choose which side for magit windows to open on.
- `Hide-status-sections`: Hide listed sections from status view.
- `Quick-switch-enabled`: Automatically confirm switch menu after enabling a switch (e.g. --force)
- More interactivity in second-tier views (commit view, stash view, etc)
- More diffing features

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `magit.status` | Magit Status | edamagit |
| `magit.dispatch` | Magit Dispatch | edamagit |
| `magit.file-popup` | Magit File Popup | edamagit |
| `magit.visit-at-point` | Magit Visit-at-point | edamagit |
| `magit.apply-at-point` | Magit Apply-at-point | edamagit |
| `magit.discard-at-point` | Magit Discard-at-point | edamagit |
| `magit.reverse-at-point` | Magit Reverse-at-point | edamagit |
| `magit.commit` | Magit Commit | edamagit |

*(Plus 36 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `magit.display-buffer-function` | `string` | Choose where new buffers will be displayed |
| `magit.code-path` | `string` | Choose specific path to execude vscode |
| `magit.forge-enabled` | `boolean` | Enable Forge functionality (show pull requests, issues, etc from  |
| `magit.hide-status-sections` | `array` | Section names to be hidden in status view |
| `magit.quick-switch-enabled` | `boolean` | Enable automatic confirm for switch menu after enabling a switch  |
| `magit.git-path` | `['string', 'null', 'array']` | Like `git |

*(Supports 8 total configurable settings in `.vscode/settings.json`)*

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
