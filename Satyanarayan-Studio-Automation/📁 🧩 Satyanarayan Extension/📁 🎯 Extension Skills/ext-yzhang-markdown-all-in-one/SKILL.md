---
name: ext-yzhang-markdown-all-in-one
description: %ext.description%
version: 3.6.2
type: extension_parity_skill
author: yzhang
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ %ext.displayName% — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Markdown Linter & Quality Checker  
> 📦 **Extension ID**: `yzhang.markdown-all-in-one` (v3.6.2)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `yzhang.markdown-all-in-one` |
| **Display Name** | `%ext.displayName%` |
| **Publisher** | `yzhang` |
| **Version** | `v3.6.2` |
| **Categories** | `Programming Languages, Formatters, Other` |
| **Headless CLI Command** | `python studio.py mob md <file>` |

---

## 📖 What This Extension Does
%ext.description%

### 🌟 Key Highlights & Capabilities
- [Features](#features)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Table of contents](#table-of-contents)
- [List editing](#list-editing)
- [Print Markdown to HTML](#print-markdown-to-html)
- [GitHub Flavored Markdown](#github-flavored-markdown)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `markdown.extension.toc.create` | %command.toc.create.title% | Markdown All in One |
| `markdown.extension.toc.update` | %command.toc.update.title% | Markdown All in One |
| `markdown.extension.toc.addSecNumbers` | %command.toc.addSecNumbers.title% | Markdown All in One |
| `markdown.extension.toc.removeSecNumbers` | %command.toc.removeSecNumbers.title% | Markdown All in One |
| `markdown.extension.printToHtml` | %command.printToHtml.title% | Markdown All in One |
| `markdown.extension.printToHtmlBatch` | %command.printToHtmlBatch.title% | Markdown All in One |
| `markdown.extension.editing.toggleCodeSpan` | %command.editing.toggleCodeSpan.title% | Markdown All in One |
| `markdown.extension.editing.toggleMath` | %command.editing.toggleMath.title% | Markdown All in One |

*(Plus 7 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `markdown.extension.completion.enabled` | `boolean` | %config |
| `markdown.extension.completion.respectVscodeSearchExclude` | `boolean` | %config |
| `markdown.extension.completion.root` | `string` | %config |
| `markdown.extension.italic.indicator` | `string` | %config |
| `markdown.extension.bold.indicator` | `string` | %config |
| `markdown.extension.katex.macros` | `object` | %config |

*(Supports 40 total configurable settings in `.vscode/settings.json`)*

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
