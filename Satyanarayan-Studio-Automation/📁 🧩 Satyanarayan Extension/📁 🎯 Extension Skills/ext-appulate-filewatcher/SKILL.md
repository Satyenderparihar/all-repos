---
name: ext-appulate-filewatcher
description: Watch file or folder changes, and run matched command scripts.
version: 1.0.3
type: extension_parity_skill
author: appulate
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ File Watcher — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: File Watcher Headless Automation  
> 📦 **Extension ID**: `appulate.filewatcher` (v1.0.3)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `appulate.filewatcher` |
| **Display Name** | `File Watcher` |
| **Publisher** | `appulate` |
| **Version** | `v1.0.3` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob filewatcher` |

---

## 📖 What This Extension Does
Watch file or folder changes, and run matched command scripts.

### 🌟 Key Highlights & Capabilities
- Following two events: onSaveDocument and onFolderChange:
- onFileChange** - allows to track changes to the contents of an existing file
- onFolderChange** - allows to track the deletion, addition and modification of files
- case insensitive** workspace root folder
- Configure multiple commands that run when the event happened
- Regex pattern matching for files that trigger commands running

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.enableFileWatcher` | File Watcher: Enable | File Watcher |
| `extension.disableFileWatcher` | File Watcher: Disable | File Watcher |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `filewatcher.autoClearConsole` | `boolean` | Automatically clear the console on each save before running comma |
| `filewatcher.shell` | `number` | Shell to execute the command with (gets passed to child_process |
| `filewatcher.commands` | `array` | array of commands |
| `appulateinc.filewatcher` | `object` | appulateinc |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob filewatcher
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for File Watcher on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob filewatcher
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when File Watcher capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
