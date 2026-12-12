---
name: ext-alefragnani-project-manager
description: Easily switch between projects
version: 13.1.1
type: extension_parity_skill
author: alefragnani
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Project Manager — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Project Manager Headless Automation  
> 📦 **Extension ID**: `alefragnani.project-manager` (v13.1.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `alefragnani.project-manager` |
| **Display Name** | `Project Manager` |
| **Publisher** | `alefragnani` |
| **Version** | `v13.1.1` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob project-mana` |

---

## 📖 What This Extension Does
Easily switch between projects

### 🌟 Key Highlights & Capabilities
- Improved **Tags** support
- Improved **auto-detected projects** support
- Fully Open Source again
- Adds **Profile** support
- Highlights the current project in the Side Bar
- Published to **Open VSX**

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `projectManager.saveProject` | %projectManager.commands.saveProject.title% | Project Manager |
| `projectManager.listProjects` | %projectManager.commands.listProjects.title% | Project Manager |
| `projectManager.listProjectsNewWindow` | %projectManager.commands.listProjectsNewWindow.title% | Project Manager |
| `projectManager.editProjects` | %projectManager.commands.editProjects.title% | Project Manager |
| `_projectManager.viewAsTags#sideBarFavorites` | %projectManager.commands.viewAsTags#sideBarFavorites.title% | Project Manager |
| `_projectManager.viewAsList#sideBarFavorites` | %projectManager.commands.viewAsList#sideBarFavorites.title% | Project Manager |
| `_projectManager.sortBySaved#sideBarFavorites` | %projectManager.commands.sortBySaved#sideBarFavorites.title% | Project Manager |
| `_projectManager.sortByName#sideBarFavorites` | %projectManager.commands.sortByName#sideBarFavorites.title% | Project Manager |

*(Plus 41 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `projectManager.showProjectNameInStatusBar` | `boolean` | %projectManager |
| `projectManager.openInNewWindowWhenClickingInStatusBar` | `boolean` | %projectManager |
| `projectManager.removeCurrentProjectFromList` | `boolean` | %projectManager |
| `projectManager.sortList` | `string` | %projectManager |
| `projectManager.groupList` | `boolean` | %projectManager |
| `projectManager.projectsLocation` | `string` | %projectManager |

*(Supports 33 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob project-mana
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Project Manager on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob project-mana
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Project Manager capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
