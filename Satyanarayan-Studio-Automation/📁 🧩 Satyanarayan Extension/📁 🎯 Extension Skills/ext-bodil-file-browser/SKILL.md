---
name: ext-bodil-file-browser
description: A nicer alternative to the file open dialog.
version: 0.2.11
type: extension_parity_skill
author: bodil
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ File Browser — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Smart File & Folder Creator  
> 📦 **Extension ID**: `bodil.file-browser` (v0.2.11)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `bodil.file-browser` |
| **Display Name** | `File Browser` |
| **Publisher** | `bodil` |
| **Version** | `v0.2.11` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob file <path>` |

---

## 📖 What This Extension Does
A nicer alternative to the file open dialog.

### 🌟 Key Highlights & Capabilities
- A fully keyboard driven file open dialog: bind `file-browser.open` to `Ctrl+O` (or `C-x C-f` if
- Start typing a file name to quickly find it in the current folder. Use `Tab` to autocomplete.
- Automatically create files and folders just by typing their names and selecting the option that
- Easy navigation in and out of folders by using the left and right arrow keys.
- Navigate to your home folder by typing `~/` into the search box, or step up to the parent folder
- Perform file operations like rename and delete by stepping into a file with the right arrow key,

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `file-browser.open` | File Browser: Open | File Browser |
| `file-browser.rename` | File Browser: Rename | File Browser |
| `file-browser.stepIn` | File Browser: Step In | File Browser |
| `file-browser.stepOut` | File Browser: Step Out | File Browser |
| `file-browser.actions` | File Browser: Actions | File Browser |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `file-browser.removeIgnoredFiles` | `boolean` | Never show or match files that are hidden when matching by either |
| `file-browser.hideDotfiles` | `boolean` | When filtering by name, hide unmatched dotfiles (files whose name |
| `file-browser.hideIgnoredFiles` | `boolean` | When filtering by name, hide unmatched files according to rules i |
| `file-browser.labelIgnoredFiles` | `boolean` | Label files hidden by a ` |
| `file-browser.ignoreFileTypes` | `array` | A list of ` |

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
