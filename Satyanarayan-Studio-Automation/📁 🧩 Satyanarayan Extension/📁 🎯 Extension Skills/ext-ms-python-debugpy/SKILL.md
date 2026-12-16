---
name: ext-ms-python-debugpy
description: Python Debugger extension using debugpy.
version: 2026.6.0
type: extension_parity_skill
author: ms-python
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Python Debugger — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Headless Pipeline & Script Runner  
> 📦 **Extension ID**: `ms-python.debugpy` (v2026.6.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ms-python.debugpy` |
| **Display Name** | `Python Debugger` |
| **Publisher** | `ms-python` |
| **Version** | `v2026.6.0` |
| **Categories** | `Debuggers` |
| **Headless CLI Command** | `python studio.py mob run` |

---

## 📖 What This Extension Does
Python Debugger extension using debugpy.

### 🌟 Key Highlights & Capabilities
- The Python extension offers the python debugger extension as an optional installation, including it during the setup process.
- This extension is supported for all [actively supported versions](https://devguide.python.org/#status-of-python-branches) of the Python language. See below for support on deprecated Python versions.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `debugpy.debugInTerminal` | %debugpy.command.debugInTerminal.title% | Python Debugger |
| `debugpy.debugUsingLaunchConfig` | %debugpy.command.debugUsingLaunchConfig.title% | Python Debugger |
| `debugpy.clearCacheAndReload` | %debugpy.command.clearCacheAndReload.title% | Python Debugger |
| `debugpy.viewOutput` | %debugpy.command.viewOutput.title% | Python Debugger |
| `debugpy.reportIssue` | %debugpy.command.reportIssue.title% | Python Debugger |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `debugpy.debugJustMyCode` | `boolean` | %debugpy |
| `debugpy.showPythonInlineValues` | `boolean` | %debugpy |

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
