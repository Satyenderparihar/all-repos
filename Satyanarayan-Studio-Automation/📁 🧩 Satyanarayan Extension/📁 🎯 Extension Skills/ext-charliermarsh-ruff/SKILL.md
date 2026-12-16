---
name: ext-charliermarsh-ruff
description: A Visual Studio Code extension with support for the Ruff linter and formatter for Python.
version: 2026.94.0
type: extension_parity_skill
author: charliermarsh
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Ruff — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Universal Code Formatter & Space Purger  
> 📦 **Extension ID**: `charliermarsh.ruff` (v2026.94.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `charliermarsh.ruff` |
| **Display Name** | `Ruff` |
| **Publisher** | `charliermarsh` |
| **Version** | `v2026.94.0` |
| **Categories** | `Programming Languages, Linters, Formatters` |
| **Headless CLI Command** | `python studio.py mob format` |

---

## 📖 What This Extension Does
A Visual Studio Code extension with support for the Ruff linter and formatter for Python.

### 🌟 Key Highlights & Capabilities
- The VS Code [Python Environments
- A version of the VSCode [Python
- [`ruff.configuration`](https://docs.astral.sh/ruff/editors/settings/#configuration)
- [`ruff.format.backend`](https://docs.astral.sh/ruff/editors/settings/#format_backend)
- [`ruff.importStrategy`](https://docs.astral.sh/ruff/editors/settings/#importstrategy)
- [`ruff.interpreter`](https://docs.astral.sh/ruff/editors/settings/#interpreter)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `ruff.executeAutofix` | Fix all auto-fixable problems | Ruff |
| `ruff.executeFormat` | Format document | Ruff |
| `ruff.executeOrganizeImports` | Format imports | Ruff |
| `ruff.debugInformation` | Print debug information | Ruff |
| `ruff.restart` | Restart Server | Ruff |
| `ruff.showLogs` | Show client logs | Ruff |
| `ruff.showServerLogs` | Show server logs | Ruff |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `ruff.nativeServer` | `['boolean', 'string']` | Whether to use the native language server, [`ruff-lsp`](https://g |
| `ruff.configuration` | `['string', 'object']` | Configuration overrides for Ruff |
| `ruff.lint.preview` | `boolean` | Enable [preview mode](https://docs |
| `ruff.lint.select` | `array` | Set rule codes to enable |
| `ruff.lint.extendSelect` | `array` | Enable additional rule codes on top of existing configuration, in |
| `ruff.lint.ignore` | `array` | Set rule codes to disable |

*(Supports 24 total configurable settings in `.vscode/settings.json`)*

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
