---
name: ext-ms-python-black-formatter
description: %extension.description%
version: 2025.2.0
type: extension_parity_skill
author: ms-python
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Black Formatter — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Universal Code Formatter & Space Purger  
> 📦 **Extension ID**: `ms-python.black-formatter` (v2025.2.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ms-python.black-formatter` |
| **Display Name** | `Black Formatter` |
| **Publisher** | `ms-python` |
| **Version** | `v2025.2.0` |
| **Categories** | `Programming Languages, Formatters` |
| **Headless CLI Command** | `python studio.py mob format` |

---

## 📖 What This Extension Does
%extension.description%

### 🌟 Key Highlights & Capabilities
- Integrated formatting**: Once this extension is installed in VS Code, Black will be automatically available as a formatter for Python. This is because the extension ships with a Black binary. You can ensure VS Code uses Black by default for all your Python files by setting the following in your User settings (**View** > **Command Palette...** and run **Preferences: Open User Settings (JSON)**):
- Format on save**: Automatically format your Python files on save by setting the `editor.formatOnSave` setting to `true` and the `editor.defaultFormatter` setting to `ms-python.black-formatter`. You can also enable format on save for Python files only by adding the following to your settings:
- Customize Black**: You can customize the behavior of Black by setting the `black-formatter.args` setting.
- If the `black-formatter.importStrategy` setting is set to `fromEnvironment` but Black is not found in the selected environment, this extension will fallback to using the Black binary that is shipped with the extension. However, if there are dependencies installed in the environment, those dependencies will be used along with the shipped Black binary. This can lead to problems if the dependencies are not compatible with the shipped Black binary.
- Set the `black-formatter.importStrategy` setting to `useBundled` and the `black-formatter.path` setting to point to the custom binary of Black you want to use; or
- Install Black in the selected environment.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `black-formatter.restart` | %command.restartServer% | Black Formatter |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `black-formatter.args` | `array` | %settings |
| `black-formatter.cwd` | `string` | %settings |
| `black-formatter.importStrategy` | `string` | %settings |
| `black-formatter.interpreter` | `array` | %settings |
| `black-formatter.path` | `array` | %settings |
| `black-formatter.showNotifications` | `string` | %settings |

*(Supports 7 total configurable settings in `.vscode/settings.json`)*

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
