---
name: ext-sleistner-vscode-fileutils
description: A convenient way of creating, duplicating, moving, renaming and deleting files and directories.
version: 3.10.3
type: extension_parity_skill
author: sleistner
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ File Utils — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Smart File & Folder Creator  
> 📦 **Extension ID**: `sleistner.vscode-fileutils` (v3.10.3)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `sleistner.vscode-fileutils` |
| **Display Name** | `File Utils` |
| **Publisher** | `sleistner` |
| **Version** | `v3.10.3` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob file <path>` |

---

## 📖 What This Extension Does
A convenient way of creating, duplicating, moving, renaming and deleting files and directories.

### 🌟 Key Highlights & Capabilities
- Right click on a file or folder in the Explorer pane or in a file tab.
- Select one of those command: `Copy Name`, `Duplicate...`, `Move...`, `Rename...`, `Delete...`.
- For comand `Copy name`, the file name is copied to the clipboard.
- For other command, answer the additional info requested:
- Duplicate: update path to duplicate near where the command palette is displayed.
- Move: update path to move to near where the command palette is displayed.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `fileutils.renameFile` | Rename... | File Utils |
| `fileutils.moveFile` | Move... | File Utils |
| `fileutils.duplicateFile` | Duplicate... | File Utils |
| `fileutils.removeFile` | Delete | File Utils |
| `fileutils.newFile` | New File Relative to Current View... | File Utils |
| `fileutils.newFileAtRoot` | New File Relative to Project Root... | File Utils |
| `fileutils.newFolder` | New Folder Relative to Current View... | File Utils |
| `fileutils.newFolderAtRoot` | New Folder Relative to Project Root... | File Utils |

*(Plus 1 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `fileutils.typeahead.enabled` | `boolean` | Controls whether to show a directory selector for new file and ne |
| `fileutils.duplicateFile.typeahead.enabled` | `boolean` | Controls whether to show a directory selector for the duplicate f |
| `fileutils.moveFile.typeahead.enabled` | `boolean` | Controls whether to show a directory selector for the move file c |
| `fileutils.newFile.typeahead.enabled` | `boolean` | Controls whether to show a directory selector for the new file co |
| `fileutils.newFolder.typeahead.enabled` | `boolean` | Controls whether to show a directory selector for new folder comm |
| `fileutils.inputBox.pathType` | `string` | Controls the path that is shown in the input box |

*(Supports 10 total configurable settings in `.vscode/settings.json`)*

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
