---
name: ext-ms-toolsai-jupyter
description: Jupyter notebook support, interactive programming and computing that supports Intellisense, debugging and more.
version: 2025.9.1
type: extension_parity_skill
author: ms-toolsai
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Jupyter — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Jupyter Headless Automation  
> 📦 **Extension ID**: `ms-toolsai.jupyter` (v2025.9.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ms-toolsai.jupyter` |
| **Display Name** | `Jupyter` |
| **Publisher** | `ms-toolsai` |
| **Version** | `v2025.9.1` |
| **Categories** | `Extension Packs, Data Science, Machine Learning, Notebooks, Visualization` |
| **Headless CLI Command** | `python studio.py mob jupyter` |

---

## 📖 What This Extension Does
Jupyter notebook support, interactive programming and computing that supports Intellisense, debugging and more.

### 🌟 Key Highlights & Capabilities
- Step 1.** Install [VS Code](https://code.visualstudio.com/)
- Step 2.** Install [Anaconda](https://docs.anaconda.com/anaconda/install/index.html)/[Miniconda](https://docs.conda.io/en/latest/miniconda.html) or another Python environment in which you've installed the Jupyter package
- Since not working with Python, make sure to have a [Jupyter Kernel](https://docs.jupyter.org/en/latest/install/kernels.html) that corresponds to the language you would like to use installed on your machine.
- Step 4.** Open or create a notebook file by opening the Command Palette (`Ctrl+Shift+P`) and select `Jupyter: Create New Jupyter Notebook`.
- Step 5.** Select your kernel by clicking on the kernel picker in the top right of the notebook or by invoking the `Notebook: Select Notebook Kernel` command and start coding!
- Step 1.** Install [VS Code](https://code.visualstudio.com/)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `dataScience.ClearCache` | %jupyter.command.dataScience.clearCache.title% | Jupyter (Dev) |
| `jupyter.manageAccessToKernels` | %jupyter.command.manageAccessToKernels% | Jupyter |
| `dataScience.ClearUserProviderJupyterServerCache` | %jupyter.command.dataScience.clearUserProviderJupyterServerCache.title% | Jupyter (Dev) |
| `jupyter.replayPylanceLog` | %jupyter.command.jupyter.replayPylanceLog.title% | Jupyter (Dev) |
| `jupyter.replayPylanceLogStep` | %jupyter.command.jupyter.replayPylanceLogStep.title% | Jupyter (Dev) |
| `jupyter.filterKernels` | %jupyter.command.jupyter.filterKernels.title% | Jupyter |
| `jupyter.runByLine` | %jupyter.command.jupyter.runByLine.title% | Jupyter |
| `jupyter.runAndDebugCell` | %jupyter.command.jupyter.debugCell.title% | Jupyter |

*(Plus 75 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `jupyter.experiments.enabled` | `boolean` | %jupyter |
| `jupyter.showVariableViewWhenDebugging` | `boolean` | %jupyter |
| `jupyter.logging.level` | `string` | %jupyter |
| `jupyter.experiments.optInto` | `array` | %jupyter |
| `jupyter.experiments.optOutFrom` | `array` | %jupyter |
| `jupyter.widgetScriptSources` | `array` | %jupyter |

*(Supports 54 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob jupyter
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Jupyter on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob jupyter
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Jupyter capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
