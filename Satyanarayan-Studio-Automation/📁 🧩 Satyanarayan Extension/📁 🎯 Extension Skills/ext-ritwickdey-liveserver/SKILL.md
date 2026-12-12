---
name: ext-ritwickdey-liveserver
description: Launch a development local Server with live reload feature for static & dynamic pages
version: 5.7.10
type: extension_parity_skill
author: ritwickdey
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Live Server — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Live Server Headless Automation  
> 📦 **Extension ID**: `ritwickdey.liveserver` (v5.7.10)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ritwickdey.liveserver` |
| **Display Name** | `Live Server` |
| **Publisher** | `ritwickdey` |
| **Version** | `v5.7.10` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob liveserver` |

---

## 📖 What This Extension Does
Launch a development local Server with live reload feature for static & dynamic pages

### 🌟 Key Highlights & Capabilities
- A Quick Development Live Server with live browser reload.
- Start or Stop server by a single click from status bar.
- Open a HTML file to browser from Explorer menu.[[Quick Gif Demo](https://github.com/ritwickdey/vscode-live-server/blob/HEAD/images/Screenshot/vscode-live-server-explorer-menu-demo-1.gif?raw=true)].
- Support for excluding files for change detection.
- Hot Key control.
- Customizable Port Number, Server Root, default browser.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.liveServer.goOffline` | Stop Live Server | Live Server |
| `extension.liveServer.goOnline` | Open with Live Server | Live Server |
| `extension.liveServer.changeWorkspace` | Change Live Server workspace | Live Server |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `liveServer.settings.port` | `['number']` | Set Custom Port Number of Live Server |
| `liveServer.settings.root` | `['string']` | Set Custom root of Live Server |
| `liveServer.settings.CustomBrowser` | `['string', 'null']` | Specify custom browser settings for Live Server |
| `liveServer.settings.ChromeDebuggingAttachment` | `['boolean']` | Enable Chrome Debugging Attachment to Live Server at Debuging Por |
| `liveServer.settings.AdvanceCustomBrowserCmdLine` | `['string', 'null']` | Note: If it is not Null, It will override CustomBrowser and Chrom |
| `liveServer.settings.showOnStatusbar` | `boolean` | Change this to false if you don't want the button to show in the  |

*(Supports 22 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob liveserver
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Live Server on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob liveserver
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Live Server capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
