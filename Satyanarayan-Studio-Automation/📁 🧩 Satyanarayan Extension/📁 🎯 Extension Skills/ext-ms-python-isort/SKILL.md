---
name: ext-ms-python-isort
description: %extension.description%
version: 2025.0.0
type: extension_parity_skill
author: ms-python
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ isort — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Universal Code Formatter & Space Purger  
> 📦 **Extension ID**: `ms-python.isort` (v2025.0.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ms-python.isort` |
| **Display Name** | `isort` |
| **Publisher** | `ms-python` |
| **Version** | `v2025.0.0` |
| **Categories** | `Programming Languages, Formatters` |
| **Headless CLI Command** | `python studio.py mob format` |

---

## 📖 What This Extension Does
%extension.description%

### 🌟 Key Highlights & Capabilities
- Integrated Import Sorting**: Once this extension is installed in Visual Studio Code, isort is automatically registered as an import organizer. You can use `Shift + Alt + O` to trigger the organize imports editor action. You can also trigger this from the quick fix available when imports are not organized.
- Customizable isort Arguments**: You can customize the arguments passed to isort by modifying the `isort.args` setting.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `isort.restart` | %command.restartServer% | isort |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `isort.args` | `array` | %settings |
| `isort.check` | `boolean` | %settings |
| `isort.importStrategy` | `string` | %settings |
| `isort.interpreter` | `array` | %settings |
| `isort.path` | `array` | %settings |
| `isort.serverEnabled` | `boolean` | %settings |

*(Supports 8 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob format
```

### 💡 Mobile Execution Details
- **Headless Action**: Auto-fixes PEP8 syntax, normalizes JSON indentation (2-space), and purges invisible trailing spaces.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob format
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered automatically on file save or before pushing to Git remote.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
