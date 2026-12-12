---
name: ext-cweijan-vscode-database-client2
description: Database Management for MariaDB/SQLite, supports executing SQL.
version: 9.0.2
type: extension_parity_skill
author: cweijan
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Database Client — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Database Client Headless Automation  
> 📦 **Extension ID**: `cweijan.vscode-database-client2` (v9.0.2)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `cweijan.vscode-database-client2` |
| **Display Name** | `Database Client` |
| **Publisher** | `cweijan` |
| **Version** | `v9.0.2` |
| **Categories** | `Programming Languages, Keymaps` |
| **Headless CLI Command** | `python studio.py mob vscode-datab` |

---

## 📖 What This Extension Does
Database Management for MariaDB/SQLite, supports executing SQL.

### 🌟 Key Highlights & Capabilities
- SQL IntelliSense and auto-completion
- Snippets: `sel`, `del`, `ins`, `upd`, `joi`, etc.
- Run current/selected SQL** — `Ctrl+Enter` / `Cmd+Enter`
- Run all SQL** — `Ctrl+Shift+Enter` / `Cmd+Shift+Enter`
- Run in new panel** — `Ctrl+Alt+Enter` / `Cmd+Ctrl+Enter`
- [Yarn](https://yarnpkg.com/)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `mysql2.refresh` | %command.refresh% | Database Client |
| `mysql2.refresh.all` | %command.refresh% | Database Client |
| `mysql.name.copy` | %command.name.copy% | Database Client |
| `mysql.console.open` | %command.console.open% | Database Client |
| `mysql.server.info` | %command.server.info% | Database Client |
| `mysql.node.create` | %command.node.create% | Database Client |
| `mysql.runSQL` | %command.runSQL% | Database Client |
| `mysql.runSQLInNew` | %command.runSQLInNew% | Database Client |

*(Plus 179 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `database-client.completionTriggerKey` | `array` | %config |
| `database-client.enableFlexibleSQLParser` | `boolean` | %config |
| `database-client.executeCursorSQLByShortcut` | `boolean` | %config |
| `database-client.confirmWhenUpdateWithoutWhere` | `boolean` | %config |
| `database-client.splitSQLByNewLine` | `boolean` | %config |
| `database-client.variableIndicator` | `array` | %config |

*(Supports 30 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-datab
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Database Client on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-datab
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Database Client capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
