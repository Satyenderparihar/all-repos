---
name: ext-vscodevim-vim
description: Vim emulation for Visual Studio Code
version: 1.32.4
type: extension_parity_skill
author: vscodevim
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Vim — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Vim Headless Automation  
> 📦 **Extension ID**: `vscodevim.vim` (v1.32.4)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `vscodevim.vim` |
| **Display Name** | `Vim` |
| **Publisher** | `vscodevim` |
| **Version** | `v1.32.4` |
| **Categories** | `Other, Keymaps` |
| **Headless CLI Command** | `python studio.py mob vim` |

---

## 📖 What This Extension Does
Vim emulation for Visual Studio Code

### 🌟 Key Highlights & Capabilities
- 📃 Our [change log](https://github.com/VSCodeVim/Vim/blob/HEAD/CHANGELOG.md) outlines the breaking/major/minor updates between releases.
- Report missing features/bugs on [GitHub](https://github.com/VSCodeVim/Vim/issues).
- [💾 Installation](#-installation)
- [Windows](#windows)
- [⚙️ Settings](#️-settings)
- [Quick Example](#quick-example)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `toggleVim` | Vim: Toggle Vim Mode | Vim |
| `vim.showQuickpickCmdLine` | Vim: Show Command Line | Vim |
| `vim.editVimrc` | Vim: Edit .vimrc | Vim |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `vim.normalModeKeyBindings` | `array` | Remapped keys in Normal mode |
| `vim.normalModeKeyBindingsNonRecursive` | `array` | Non-recursive remapped keys in Normal mode |
| `vim.operatorPendingModeKeyBindings` | `array` | Remapped keys in OperatorPending mode |
| `vim.operatorPendingModeKeyBindingsNonRecursive` | `array` | Non-recursive remapped keys in OperatorPending mode |
| `vim.useCtrlKeys` | `boolean` | Enable some Vim Ctrl key commands that override otherwise common  |
| `vim.leader` | `string` | What key should `<leader>` map to in remappings? |

*(Supports 111 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vim
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Vim on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vim
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Vim capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
