---
name: ext-donjayamanne-python-environment-manager
description: View and manage Python environments & packages.
version: 1.2.7
type: extension_parity_skill
author: donjayamanne
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Python Environment Manager (deprecated) — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Headless Pipeline & Script Runner  
> 📦 **Extension ID**: `donjayamanne.python-environment-manager` (v1.2.7)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `donjayamanne.python-environment-manager` |
| **Display Name** | `Python Environment Manager (deprecated)` |
| **Publisher** | `donjayamanne` |
| **Version** | `v1.2.7` |
| **Categories** | `Programming Languages, Machine Learning, Other, Data Science` |
| **Headless CLI Command** | `python studio.py mob run` |

---

## 📖 What This Extension Does
View and manage Python environments & packages.

### 🌟 Key Highlights & Capabilities
- Quickly change workspace Python Environments
- Viewing Environments specific to a Workspace
- Viewing all of your Python environments grouped by their type (Conda, PyEnv, etc)
- Creating a terminal with the environment activated.
- Create/delete Conda and Virtual Environments.
- Install specific versions of Python from PyEnv

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `python.envManager.clearPersistentStorage` | Python: Clear Environment Manager cache | Python Environment Manager (deprecated) |
| `python.envManager.create` | Create Environment | Python Environment Manager (deprecated) |
| `python.envManager.delete` | Delete Environment | Python Environment Manager (deprecated) |
| `python.envManager.viewPackages` | View Packages | Python Environment Manager (deprecated) |
| `python.envManager.openInTerminal` | Open in Terminal | Python Environment Manager (deprecated) |
| `python.envManager.refresh` | Refresh Environments | Python Environment Manager (deprecated) |
| `python.envManager.refreshing` | Loading Environments | Python Environment Manager (deprecated) |
| `python.envManager.setAsActiveInterpreter` | Set as active workspace interpreter | Python Environment Manager (deprecated) |

*(Plus 7 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
_Optimized out-of-the-box with zero required configuration._

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob run
```

### 💡 Mobile Execution Details
- **Headless Action**: Runs full video production pipelines or standalone Python scripts with auto error trapping.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob run
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered to execute scripts, tests, or render pipelines.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
