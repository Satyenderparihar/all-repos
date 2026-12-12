---
name: ext-esbenp-prettier-vscode
description: Code formatter using prettier
version: 12.4.0
type: extension_parity_skill
author: esbenp
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Prettier - Code formatter — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Universal Code Formatter & Space Purger  
> 📦 **Extension ID**: `esbenp.prettier-vscode` (v12.4.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `esbenp.prettier-vscode` |
| **Display Name** | `Prettier - Code formatter` |
| **Publisher** | `esbenp` |
| **Version** | `v12.4.0` |
| **Categories** | `Formatters` |
| **Headless CLI Command** | `python studio.py mob format` |

---

## 📖 What This Extension Does
Code formatter using prettier

### 🌟 Key Highlights & Capabilities
- Prettier not formatting files
- Unexpected formatting results
- Performance issues
- Plugin problems
- Configuration issues

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `prettier.createConfigFile` | %ext.command.createConfigFile.title% | Prettier - Code formatter |
| `prettier.forceFormatDocument` | %ext.command.forceFormatDocument.title% | Prettier - Code formatter |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `prettier.disableLanguages` | `array` | %ext |
| `prettier.documentSelectors` | `array` | %ext |
| `prettier.enable` | `boolean` | %ext |
| `prettier.requireConfig` | `boolean` | %ext |
| `prettier.resolveGlobalModules` | `boolean` | %ext |
| `prettier.withNodeModules` | `boolean` | %ext |

*(Supports 35 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob format
```

### 💡 Mobile Execution Details
- **Headless Action**: Auto-fixes PEP8 syntax, normalizes JSON indentation (2-space), and purges invisible trailing spaces.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob format
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered automatically on file save or before pushing to Git remote.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
