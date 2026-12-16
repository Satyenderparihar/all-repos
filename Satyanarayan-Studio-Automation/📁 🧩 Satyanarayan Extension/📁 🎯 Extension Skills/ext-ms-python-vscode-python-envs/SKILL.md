---
name: ext-ms-python-vscode-python-envs
description: Provides a unified python environment experience
version: 1.20.1
type: extension_parity_skill
author: ms-python
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Python Environments — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Headless Pipeline & Script Runner  
> 📦 **Extension ID**: `ms-python.vscode-python-envs` (v1.20.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ms-python.vscode-python-envs` |
| **Display Name** | `Python Environments` |
| **Publisher** | `ms-python` |
| **Version** | `v1.20.1` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob run` |

---

## 📖 What This Extension Does
Provides a unified python environment experience

### 🌟 Key Highlights & Capabilities
- 🌐 Create, delete, and manage environments
- 📦 Install and uninstall packages within the selected environment
- ✅ Create activated terminals
- 🖌️ Add and create new Python projects
- Your default environment manager (e.g., `venv`)
- The latest Python version

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `python-envs.setEnvManager` | %python-envs.setEnvManager.title% | Python |
| `python-envs.setPkgManager` | %python-envs.setPkgManager.title% | Python |
| `python-envs.addPythonProject` | %python-envs.addPythonProject.title% | Python |
| `python-envs.addPythonProjectGivenResource` | %python-envs.addPythonProjectGivenResource.title% | Python |
| `python-envs.removePythonProject` | %python-envs.removePythonProject.title% | Python |
| `python-envs.create` | %python-envs.create.title% | Python |
| `python-envs.createAny` | %python-envs.createAny.title% | Python |
| `python-envs.set` | %python-envs.set.title% | Python |

*(Plus 24 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `python-envs.defaultEnvManager` | `string` | %python-envs |
| `python-envs.defaultPackageManager` | `string` | %python-envs |
| `python-envs.pythonProjects` | `array` | %python-envs |
| `python-envs.terminal.showActivateButton` | `boolean` | %python-envs |
| `python-envs.terminal.autoActivationType` | `string` | %python-envs |
| `python.terminal.useEnvFile` | `boolean` | %python-envs |

*(Supports 9 total configurable settings in `.vscode/settings.json`)*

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
