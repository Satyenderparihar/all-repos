---
name: ext-steoates-autoimport
description: Automatically finds, parses and provides code actions and code completion for all available imports. Works with Typescript and TSX
version: 1.5.3
type: extension_parity_skill
author: steoates
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Auto Import — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Auto Import Headless Automation  
> 📦 **Extension ID**: `steoates.autoimport` (v1.5.3)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `steoates.autoimport` |
| **Display Name** | `Auto Import` |
| **Publisher** | `steoates` |
| **Version** | `v1.5.3` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob autoimport` |

---

## 📖 What This Extension Does
Automatically finds, parses and provides code actions and code completion for all available imports. Works with Typescript and TSX

### 🌟 Key Highlights & Capabilities
- Finally merged long awaited pull requsts :)
- Multi-root workspace ready!
- Added support for Enum & Type imports.
- Added ability to toggle semi colons - see setting useSemiColon.
- Added [AI] before import statements - so you know if its come from Auto Import or Typescript.
- Fix for imports not being merged.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.scanNodeModules` | Scan node_modules for imports | Auto Import |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `autoimport.filesToScan` | `string` | Glob for files to watch and scan, e |
| `autoimport.showNotifications` | `boolean` | Specifies wether to show notifications from Auto Import |
| `autoimport.doubleQuotes` | `boolean` | Specifies wether to use double quotes |
| `autoimport.spaceBetweenBraces` | `boolean` | Specifies wether to use spaces between first and last brace |
| `autoimport.autoComplete` | `boolean` | Adds found items to intellisense and automatically imports then |
| `autoimport.useSemiColon` | `boolean` | Use ; at the end of a line e |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob autoimport
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Auto Import on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob autoimport
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Auto Import capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
