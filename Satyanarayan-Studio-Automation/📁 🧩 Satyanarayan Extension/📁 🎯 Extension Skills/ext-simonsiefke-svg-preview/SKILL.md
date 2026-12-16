---
name: ext-simonsiefke-svg-preview
description: Preview for Svg files
version: 2.8.3
type: extension_parity_skill
author: SimonSiefke
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Svg Preview — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Svg Preview Headless Automation  
> 📦 **Extension ID**: `simonsiefke.svg-preview` (v2.8.3)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `simonsiefke.svg-preview` |
| **Display Name** | `Svg Preview` |
| **Publisher** | `SimonSiefke` |
| **Version** | `v2.8.3` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob svg-preview` |

---

## 📖 What This Extension Does
Preview for Svg files

### 🌟 Key Highlights & Capabilities
- Live editing of svg files and svg's inside files
- Panning and zooming of the preview (up to 32767%)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `svgPreview.showPreview` | Open Preview | Svg Preview |
| `svgPreview.showPreviewToSide` | Open Preview to the Side | Svg Preview |
| `svgPreview.reloadPreview` | Reload Preview | Svg Preview |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `svgPreview.autoOpen` | `boolean` | Automatically open the preview when an svg file is opened |
| `svgPreview.scaleToFit` | `boolean` | Whether or not the svg should be scaled to fit the viewport or ke |
| `svgPreview.style` | `object` | Custom style for the preview |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob svg-preview
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Svg Preview on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob svg-preview
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Svg Preview capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
