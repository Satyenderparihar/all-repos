---
name: ext-njpwerner-autodocstring
description: Generates python docstrings automatically
version: 0.6.1
type: extension_parity_skill
author: njpwerner
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ autoDocstring - Python Docstring Generator — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: autoDocstring - Python Docstring Generator Headless Automation  
> 📦 **Extension ID**: `njpwerner.autodocstring` (v0.6.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `njpwerner.autodocstring` |
| **Display Name** | `autoDocstring - Python Docstring Generator` |
| **Publisher** | `njpwerner` |
| **Version** | `v0.6.1` |
| **Categories** | `Snippets, Formatters, Programming Languages` |
| **Headless CLI Command** | `python studio.py mob autodocstrin` |

---

## 📖 What This Extension Does
Generates python docstrings automatically

### 🌟 Key Highlights & Capabilities
- Quickly generate a docstring snippet that can be tabbed through.
- Choose between several different types of docstring formats.
- Infers parameter types through pep484 type hints, default values, and var names.
- Support for args, kwargs, decorators, errors, and parameter types
- [google](https://github.com/NilsJPWerner/autoDocstring/blob/HEAD/docs/google.md)
- [sphinx](https://github.com/NilsJPWerner/autoDocstring/blob/HEAD/docs/sphinx.md)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `autoDocstring.generateDocstring` | Generate Docstring | autoDocstring - Python Docstring Generator |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `autoDocstring.docstringFormat` | `string` | Which docstring format to use |
| `autoDocstring.customTemplatePath` | `string` | Path to custom docstring template (overrides docstringFormat) |
| `autoDocstring.generateDocstringOnEnter` | `boolean` | Generate docstring on pressing enter after opening a docstring (u |
| `autoDocstring.includeExtendedSummary` | `boolean` | Include [extended_summary] tag |
| `autoDocstring.includeName` | `boolean` | Include function names at the start of docstrings |
| `autoDocstring.startOnNewLine` | `boolean` | Start docstring on new line |

*(Supports 9 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob autodocstrin
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for autoDocstring - Python Docstring Generator on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob autodocstrin
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when autoDocstring - Python Docstring Generator capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
