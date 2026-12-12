---
name: ext-patbenatar-advanced-new-file
description: Create files anywhere in your workspace from the keyboard
version: 1.2.2
type: extension_parity_skill
author: patbenatar
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ advanced-new-file — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Smart File & Folder Creator  
> 📦 **Extension ID**: `patbenatar.advanced-new-file` (v1.2.2)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `patbenatar.advanced-new-file` |
| **Display Name** | `advanced-new-file` |
| **Publisher** | `patbenatar` |
| **Version** | `v1.2.2` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob file <path>` |

---

## 📖 What This Extension Does
Create files anywhere in your workspace from the keyboard

### 🌟 Key Highlights & Capabilities
- Fuzzy-matching autocomplete to create new file relative to existing path (thanks to
- Create new directories while creating a new file
- Create a directory instead of a file by suffixing the file path with `/` as
- Ignores gitignored and workspace `files.exclude` settings.
- Additional option of adding `advancedNewFile.exclude` settings to workspace
- Control the order of top convenient options ("last selection", "current file",

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.advancedNewFile` | Advanced New File | advanced-new-file |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `advancedNewFile.exclude` | `['object', 'null']` | Directories to ignore in auto-complete |
| `advancedNewFile.showInformationMessages` | `boolean` | Control whether top-bar notifications display |
| `advancedNewFile.convenienceOptions` | `array` | Convenience options display at the top of the list |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob file <path>
```

### 💡 Mobile Execution Details
- **Headless Action**: Creates nested directories and pre-populates boilerplate templates based on file extension.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob file projects/new_video/LINES.tsv
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when creating new scripts, project manifests, or utility modules.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
