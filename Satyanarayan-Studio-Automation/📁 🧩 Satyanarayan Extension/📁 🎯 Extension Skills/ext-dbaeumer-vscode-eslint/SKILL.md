---
name: ext-dbaeumer-vscode-eslint
description: Integrates ESLint JavaScript into VS Code.
version: 3.0.34
type: extension_parity_skill
author: dbaeumer
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ ESLint — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: ESLint Headless Automation  
> 📦 **Extension ID**: `dbaeumer.vscode-eslint` (v3.0.34)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `dbaeumer.vscode-eslint` |
| **Display Name** | `ESLint` |
| **Publisher** | `dbaeumer` |
| **Version** | `v3.0.34` |
| **Categories** | `Programming Languages, Linters` |
| **Headless CLI Command** | `python studio.py mob vscode-eslin` |

---

## 📖 What This Extension Does
Integrates ESLint JavaScript into VS Code.

### 🌟 Key Highlights & Capabilities
- eslint.config.js (most common)
- eslint.config.mjs
- eslint.config.cjs
- eslint.config.ts
- eslint.config.mts
- `eslint.rules.customizations` (@since 2.1.20) - force rules to report a different severity within VS Code compared to the project's true ESLint configuration. Contains these properties:

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `eslint.executeAutofix` | Fix all auto-fixable Problems | ESLint |
| `eslint.createConfig` | Create ESLint configuration | ESLint |
| `eslint.showOutputChannel` | Show Output Channel | ESLint |
| `eslint.migrateSettings` | Migrate Settings | ESLint |
| `eslint.restart` | Restart ESLint Server | ESLint |
| `eslint.revalidate` | Revalidate all open files | ESLint |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `eslint.enable` | `boolean` | Controls whether eslint is enabled or not |
| `eslint.packageManager` | `string` | The package manager you use to install node modules |
| `eslint.problems.shortenToSingleLine` | `boolean` | Shortens the text spans of underlined problems to their first rel |
| `eslint.nodeEnv` | `['string', 'null']` | The value of `NODE_ENV` to use when running eslint tasks |
| `eslint.nodePath` | `['string', 'null']` | A path added to `NODE_PATH` when resolving the eslint module |
| `eslint.options` | `object` | The eslint options object to provide args normally passed to esli |

*(Supports 40 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-eslin
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for ESLint on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-eslin
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when ESLint capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
