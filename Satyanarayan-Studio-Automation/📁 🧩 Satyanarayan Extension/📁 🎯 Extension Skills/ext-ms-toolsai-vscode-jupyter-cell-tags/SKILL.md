---
name: ext-ms-toolsai-vscode-jupyter-cell-tags
description: Jupyter Cell Tags support for VS Code
version: 0.1.9
type: extension_parity_skill
author: ms-toolsai
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Jupyter Cell Tags — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Jupyter Cell Tags Headless Automation  
> 📦 **Extension ID**: `ms-toolsai.vscode-jupyter-cell-tags` (v0.1.9)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ms-toolsai.vscode-jupyter-cell-tags` |
| **Display Name** | `Jupyter Cell Tags` |
| **Publisher** | `ms-toolsai` |
| **Version** | `v0.1.9` |
| **Categories** | `Notebooks` |
| **Headless CLI Command** | `python studio.py mob vscode-jupyt` |

---

## 📖 What This Extension Does
Jupyter Cell Tags support for VS Code

### 🌟 Key Highlights & Capabilities
- Add a tag to the cell you're on by opening the Command Palette (`Cmd+Shift+P`) and selecting **Add Cell Tag** or by clicking **+ Tag** on the cell ![Add cell tag](https://github.com/Microsoft/vscode-jupyter-cell-tags/raw/HEAD/images/add-cell-tag.png)
- Add multiple tags to the cell you're on by opening the Command Palette (`Cmd+Shift+P`) and selecting **Jupyter: Focus on Cell Tags View** and clicking on **+** ![Cell tags view](https://github.com/Microsoft/vscode-jupyter-cell-tags/raw/HEAD/images/cell-tags-view.png)
- Modify tags in the notebook's metadata (JSON format) by opening the Command Palette (`Cmd+Shift+P`) and selecting **Edit Cell Tags (JSON)** or by clicking out to it from the Cell Tags View ![Cell tags json](https://github.com/Microsoft/vscode-jupyter-cell-tags/raw/HEAD/images/cell-tags-json.png)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `jupyter-cell-tags.removeTag` | Remove Cell Tag | Jupyter Cell Tags |
| `jupyter-cell-tags.addTag` | Add Cell Tag | Jupyter Cell Tags |
| `jupyter-cell-tags.editTagsInJSON` | Edit Cell Tags (JSON) | Jupyter Cell Tags |
| `jupyter-cell-tags.paramaterize` | Mark Cell as Parameters | Jupyter Cell Tags |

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
- **Headless Action**: Executes dedicated headless CLI workflows for Jupyter Cell Tags on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-jupyt
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Jupyter Cell Tags capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
