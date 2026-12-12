---
name: ext-streetsidesoftware-code-spell-checker
description: Spelling checker for source code
version: 4.10.0
type: extension_parity_skill
author: streetsidesoftware
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Code Spell Checker — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Code Spell Checker Headless Automation  
> 📦 **Extension ID**: `streetsidesoftware.code-spell-checker` (v4.10.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `streetsidesoftware.code-spell-checker` |
| **Display Name** | `Code Spell Checker` |
| **Publisher** | `streetsidesoftware` |
| **Version** | `v4.10.0` |
| **Categories** | `Linters, Other` |
| **Headless CLI Command** | `python studio.py mob code-spell-c` |

---

## 📖 What This Extension Does
Spelling checker for source code

### 🌟 Key Highlights & Capabilities
- Click on the 💡 (lightbulb) in the left hand margin.
- [`Quick Fix`](https://code.visualstudio.com/docs/getstarted/keybindings#_rich-languages-editing) Editor action command:
- Mac: `⌘`+`.` or `Cmd`+`.`
- PC: `Ctrl`+`.`
- English (GB) - turn on by changing `"cSpell.language": "en"` to `"cSpell.language": "en-GB"`
- css, less, scss

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `cSpell.addWordToWorkspaceDictionary` | Add Word to Workspace Dictionary | Spell |
| `cSpell.addWordToFolderDictionary` | Add Word to Folder Dictionary | Spell |
| `cSpell.addWordToUserDictionary` | Add Word to User Dictionary | Spell |
| `cSpell.addWordToWorkspaceSettings` | Add Word to Workspace Settings | Spell |
| `cSpell.addWordToFolderSettings` | Add Word to Folder Settings | Spell |
| `cSpell.addWordToUserSettings` | Add Word to User Settings | Spell |
| `cSpell.enableForWorkspace` | Enable Spell Checking For Workspace | Spell |
| `cSpell.disableForWorkspace` | Disable Spell Checking For Workspace | Spell |

*(Plus 59 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `cSpell.advanced.feature.useReferenceProviderRemove` | `string` | Used to work around bugs in Reference Providers and Rename Provid |
| `cSpell.advanced.feature.useReferenceProviderWithRename` | `boolean` | Use the Reference Provider when fixing spelling issues with the R |
| `cSpell.fixSpellingWithRenameProvider` | `boolean` | Use Rename Provider when fixing spelling issues |
| `cSpell.logFile` | `string` | Have the logs written to a file instead of to VS Code |
| `cSpell.logLevel` | `string` | Set the Debug Level for logging messages |
| `cSpell.trustedWorkspace` | `boolean` | Enable loading JavaScript CSpell configuration files |

*(Supports 104 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob code-spell-c
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Code Spell Checker on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob code-spell-c
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Code Spell Checker capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
