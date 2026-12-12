---
name: ext-ms-python-python
description: Python language support with extension access points for IntelliSense (Pylance), Debugging (Python Debugger), linting, formatting, refactoring, unit tests, and more.
version: 2026.4.0
type: extension_parity_skill
author: ms-python
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Python — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Headless Pipeline & Script Runner  
> 📦 **Extension ID**: `ms-python.python` (v2026.4.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ms-python.python` |
| **Display Name** | `Python` |
| **Publisher** | `ms-python` |
| **Version** | `v2026.4.0` |
| **Categories** | `Programming Languages, Debuggers, Other, Data Science, Machine Learning` |
| **Headless CLI Command** | `python studio.py mob run` |

---

## 📖 What This Extension Does
Python language support with extension access points for IntelliSense (Pylance), Debugging (Python Debugger), linting, formatting, refactoring, unit tests, and more.

### 🌟 Key Highlights & Capabilities
- If you set this setting to `true`, you will manually opt in to using the Python Environments Extension for environment management.
- If you do not have this setting specified, you may be randomly assigned to have it turned on as we roll it out until it becomes the default experience for all users.
- [Python formatters](https://code.visualstudio.com/docs/python/formatting#_choose-a-formatter)
- [Python linters](https://code.visualstudio.com/docs/python/linting#_choose-a-linter)
- Step 1.** [Install a supported version of Python on your system](https://code.visualstudio.com/docs/python/python-tutorial#_prerequisites) (note: the system install of Python on macOS is not supported).
- Step 2.** [Install the Python extension for Visual Studio Code](https://code.visualstudio.com/docs/editor/extension-gallery).

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `python.createNewFile` | %python.command.python.createNewFile.title% | Python |
| `python.copyTestId` | %python.command.python.testing.copyTestId.title% | Python |
| `python.analysis.restartLanguageServer` | %python.command.python.analysis.restartLanguageServer.title% | Python |
| `python.clearCacheAndReload` | %python.command.python.clearCacheAndReload.title% | Python |
| `python.clearWorkspaceInterpreter` | %python.command.python.clearWorkspaceInterpreter.title% | Python |
| `python.configureTests` | %python.command.python.configureTests.title% | Python |
| `python.createTerminal` | %python.command.python.createTerminal.title% | Python |
| `python.createEnvironment` | %python.command.python.createEnvironment.title% | Python |

*(Plus 15 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `python.activeStateToolPath` | `string` | %python |
| `python.autoComplete.extraPaths` | `array` | %python |
| `python.createEnvironment.contentButton` | `string` | %python |
| `python.createEnvironment.trigger` | `string` | %python |
| `python.condaPath` | `string` | %python |
| `python.defaultInterpreterPath` | `string` | %python |

*(Supports 41 total configurable settings in `.vscode/settings.json`)*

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
