---
name: ext-gruntfuggly-todo-tree
description: Show TODO, FIXME, etc. comment tags in a tree view
version: 0.0.215
type: extension_parity_skill
author: Gruntfuggly
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Todo Tree — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Todo Tree Headless Automation  
> 📦 **Extension ID**: `gruntfuggly.todo-tree` (v0.0.215)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `gruntfuggly.todo-tree` |
| **Display Name** | `Todo Tree` |
| **Publisher** | `Gruntfuggly` |
| **Version** | `v0.0.215` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob todo-tree` |

---

## 📖 What This Extension Does
Show TODO, FIXME, etc. comment tags in a tree view

### 🌟 Key Highlights & Capabilities
- User* `rg.conf` *files are ignored.*
- `tag` - highlights just the tag
- `text` - highlights the tag and any text after the tag
- `tag-and-comment` - highlights the comment characters (or the start of the match) and the tag
- `tag-and-subTag` - as above, but allows the sub tag to be highlight too (with colours defined in custom highlights)
- `text-and-comment` - highlights the comment characters (or the start of the match), the tag and the text after the tag

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `todo-tree.showFlatView` | %todo-tree.command.showFlatView.title% | %todo-tree.command.category% |
| `todo-tree.showTagsOnlyView` | %todo-tree.command.showTagsOnlyView.title% | %todo-tree.command.category% |
| `todo-tree.showTreeView` | %todo-tree.command.showTreeView.title% | %todo-tree.command.category% |
| `todo-tree.refresh` | %todo-tree.command.refresh.title% | %todo-tree.command.category% |
| `todo-tree.expand` | %todo-tree.command.expand.title% | %todo-tree.command.category% |
| `todo-tree.collapse` | %todo-tree.command.collapse.title% | %todo-tree.command.category% |
| `todo-tree.filter` | %todo-tree.command.filter.title% | %todo-tree.command.category% |
| `todo-tree.filterClear` | %todo-tree.command.filterClear.title% | %todo-tree.command.category% |

*(Plus 23 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `todo-tree.general.debug` | `boolean` | %todo-tree |
| `todo-tree.general.enableFileWatcher` | `boolean` | %todo-tree |
| `todo-tree.general.fileWatcherGlob` | `string` | %todo-tree |
| `todo-tree.general.revealBehaviour` | `string` | %todo-tree |
| `todo-tree.general.exportPath` | `string` | %todo-tree |
| `todo-tree.general.rootFolder` | `string` | %todo-tree |

*(Supports 69 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob todo-tree
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Todo Tree on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob todo-tree
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Todo Tree capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
