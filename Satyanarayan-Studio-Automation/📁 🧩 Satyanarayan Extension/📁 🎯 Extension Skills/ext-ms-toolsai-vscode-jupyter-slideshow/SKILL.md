---
name: ext-ms-toolsai-vscode-jupyter-slideshow
description: Jupyter Slide Show support for VS Code
version: 0.1.6
type: extension_parity_skill
author: ms-toolsai
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Jupyter Slide Show — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Jupyter Slide Show Headless Automation  
> 📦 **Extension ID**: `ms-toolsai.vscode-jupyter-slideshow` (v0.1.6)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ms-toolsai.vscode-jupyter-slideshow` |
| **Display Name** | `Jupyter Slide Show` |
| **Publisher** | `ms-toolsai` |
| **Version** | `v0.1.6` |
| **Categories** | `Notebooks` |
| **Headless CLI Command** | `python studio.py mob vscode-jupyt` |

---

## 📖 What This Extension Does
Jupyter Slide Show support for VS Code

### 🌟 Key Highlights & Capabilities
- Add a slide type to the cell you're on by opening the Command Palette (`Cmd+Shift+P`) and selecting **Switch Slide Type**
- Modify slide types for notebook cells by selecting the slide type on the cell ![Modify slide type](https://github.com/Microsoft/vscode-jupyter-slideshow/raw/HEAD/images/modify-slide-type.png)
- Add or modify slide type for multiple cells by editing the notebook's metadata (JSON format) by opening the Command Palette (`Cmd+Shift+P`) and selecting **Edit Slide Type (JSON)**

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `jupyter-slideshow.switchSlideType` | Switch Slide Type | Jupyter Slide Show |
| `jupyter-slideshow.editSlideShowInJSON` | Edit Slide Type (JSON) | Jupyter Slide Show |

### ⚙️ Configurable Settings
_Optimized out-of-the-box with zero required configuration._

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-jupyt
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Jupyter Slide Show on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-jupyt
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Jupyter Slide Show capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
