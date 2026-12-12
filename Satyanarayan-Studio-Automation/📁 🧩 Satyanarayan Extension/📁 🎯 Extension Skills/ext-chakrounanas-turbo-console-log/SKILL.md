---
name: ext-chakrounanas-turbo-console-log
description: Insert debug logs in one keystroke — and with Pro, automatically remove them before every commit. AST-powered logging for JavaScript, TypeScript, Python, and PHP.
version: 3.29.0
type: extension_parity_skill
author: ChakrounAnas
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Turbo Console Log — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Turbo Console Log Headless Automation  
> 📦 **Extension ID**: `chakrounanas.turbo-console-log` (v3.29.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `chakrounanas.turbo-console-log` |
| **Display Name** | `Turbo Console Log` |
| **Publisher** | `ChakrounAnas` |
| **Version** | `v3.29.0` |
| **Categories** | `Debuggers, Programming Languages, Snippets, Visualization` |
| **Headless CLI Command** | `python studio.py mob turbo-consol` |

---

## 📖 What This Extension Does
Insert debug logs in one keystroke — and with Pro, automatically remove them before every commit. AST-powered logging for JavaScript, TypeScript, Python, and PHP.

### 🌟 Key Highlights & Capabilities
- AST-Powered Precision** – Logs are placed correctly based on code structure, handling complex patterns like ternaries, destructuring, and nested expressions
- 7 Console Methods (JS/TS)** – Dedicated commands for `console.log`, `console.info`, `console.debug`, `console.warn`, `console.error`, `console.table`, and custom log functions
- Python Methods** – Support for `print()`, `logging.debug()`, `logging.info()`, `logging.warning()`, `logging.error()`, and custom Python logging functions
- PHP Methods** – Support for `var_dump()`, `print_r()`, `error_log()`, and custom PHP logging functions
- Individual Shortcuts** – Each method has its own keyboard shortcut (⌘K combinations)
- Multi-Cursor Support** – Insert logs for multiple variables simultaneously

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `turboConsoleLog.displayLogMessage` | Turbo Console Log: Insert console log message (Legacy) | Turbo Console Log |
| `turboConsoleLog.insertConsoleLog` | Turbo Console Log: Insert console log message | Turbo Console Log |
| `turboConsoleLog.insertConsoleInfo` | Turbo Console Log: Insert console info message | Turbo Console Log |
| `turboConsoleLog.insertConsoleDebug` | Turbo Console Log: Insert console debug message | Turbo Console Log |
| `turboConsoleLog.insertConsoleTable` | Turbo Console Log: Insert console table message | Turbo Console Log |
| `turboConsoleLog.insertConsoleWarn` | Turbo Console Log: Insert console warn message | Turbo Console Log |
| `turboConsoleLog.insertConsoleError` | Turbo Console Log: Insert console error message | Turbo Console Log |
| `turboConsoleLog.insertCustomLog` | Turbo Console Log: Insert custom log message | Turbo Console Log |

*(Plus 13 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `turboConsoleLog.wrapLogMessage` | `boolean` | Determine if the log message should be wrapped or not |
| `turboConsoleLog.logMessagePrefix` | `string` | The prefix of the log message |
| `turboConsoleLog.logMessageSuffix` | `string` | The suffix of the log message |
| `turboConsoleLog.includeFilename` | `boolean` | Whether to include the file name of the log message |
| `turboConsoleLog.includeLineNum` | `boolean` | Whether to include the line number of the log message |
| `turboConsoleLog.addSemicolonInTheEnd` | `boolean` | Whether to add or not a semicolon in the end of the log message |

*(Supports 16 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob turbo-consol
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Turbo Console Log on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob turbo-consol
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Turbo Console Log capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
