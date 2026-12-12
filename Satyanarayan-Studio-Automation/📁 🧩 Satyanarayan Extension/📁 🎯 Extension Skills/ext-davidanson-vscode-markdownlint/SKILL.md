---
name: ext-davidanson-vscode-markdownlint
description: Markdown linting and style checking for Visual Studio Code
version: 0.62.1
type: extension_parity_skill
author: DavidAnson
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ markdownlint — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Markdown Linter & Quality Checker  
> 📦 **Extension ID**: `davidanson.vscode-markdownlint` (v0.62.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `davidanson.vscode-markdownlint` |
| **Display Name** | `markdownlint` |
| **Publisher** | `DavidAnson` |
| **Version** | `v0.62.1` |
| **Categories** | `Linters, Formatters` |
| **Headless CLI Command** | `python studio.py mob md <file>` |

---

## 📖 What This Extension Does
Markdown linting and style checking for Visual Studio Code

### 🌟 Key Highlights & Capabilities
- [MD001](https://github.com/DavidAnson/markdownlint/blob/v0.41.1/doc/md001.md)** *heading-increment* - Heading levels should only increment by one level at a time
- [MD003](https://github.com/DavidAnson/markdownlint/blob/v0.41.1/doc/md003.md)** *heading-style* - Heading style
- [MD004](https://github.com/DavidAnson/markdownlint/blob/v0.41.1/doc/md004.md)** *ul-style* - Unordered list style
- [MD005](https://github.com/DavidAnson/markdownlint/blob/v0.41.1/doc/md005.md)** *list-indent* - Inconsistent indentation for list items at the same level
- [MD007](https://github.com/DavidAnson/markdownlint/blob/v0.41.1/doc/md007.md)** *ul-indent* - Unordered list indentation
- [MD009](https://github.com/DavidAnson/markdownlint/blob/v0.41.1/doc/md009.md)** *no-trailing-spaces* - Trailing spaces

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `markdownlint.fixAll` | Fix all supported violations in the document | markdownlint |
| `markdownlint.lintWorkspace` | Lint all Markdown files in the workspace | markdownlint |
| `markdownlint.openConfigFile` | Create or open the configuration file for the workspace | markdownlint |
| `markdownlint.toggleLinting` | Toggle linting on/off (temporarily) | markdownlint |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `markdownlint.appliesTo` | `string` | Specifies whether to lint all files, workspace files, "project" f |
| `markdownlint.config` | `object` | markdownlint configuration object |
| `markdownlint.configFile` | `string` | Path to a configuration file that defines the base configuration |
| `markdownlint.configPointer` | `string` | JSON Pointer to a configuration object within the "configFile" fi |
| `markdownlint.customRules` | `array` | Array of paths for custom rules to include when linting |
| `markdownlint.focusMode` | `['boolean', 'integer']` | Makes it easier to focus while typing by hiding issues on or near |

*(Supports 10 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob md <file>
```

### 💡 Mobile Execution Details
- **Headless Action**: Checks markdown files for heading spacing, trailing spaces, and formatted structure.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob md README.md
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when creating or editing documentation, guides, or reports.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
