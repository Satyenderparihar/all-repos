---
name: ext-wmaurer-change-case
description: Quickly change the case (camelCase, CONSTANT_CASE, snake_case, etc) of the current selection or current word
version: 1.0.0
type: extension_parity_skill
author: wmaurer
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ change-case — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: String Casing & Naming Converter  
> 📦 **Extension ID**: `wmaurer.change-case` (v1.0.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `wmaurer.change-case` |
| **Display Name** | `change-case` |
| **Publisher** | `wmaurer` |
| **Version** | `v1.0.0` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob case <type> '<text>'` |

---

## 📖 What This Extension Does
Quickly change the case (camelCase, CONSTANT_CASE, snake_case, etc) of the current selection or current word

### 🌟 Key Highlights & Capabilities
- `extension.changeCase.commands`: List all Change Case commands, with preview if only one word is selected
- `extension.changeCase.camel`: Change Case 'camel': Convert to a string with the separators denoted by having the next letter capitalised
- `extension.changeCase.constant`: Change Case 'constant': Convert to an upper case, underscore separated string
- `extension.changeCase.dot`: Change Case 'dot': Convert to a lower case, period separated string
- `extension.changeCase.kebab`: Change Case 'kebab': Convert to a lower case, dash separated string (alias for param case)
- `extension.changeCase.lower`: Change Case 'lower': Convert to a string in lower case

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.changeCase.commands` | Change Case Commands | change-case |
| `extension.changeCase.camel` | Change Case camel | change-case |
| `extension.changeCase.constant` | Change Case constant | change-case |
| `extension.changeCase.dot` | Change Case dot | change-case |
| `extension.changeCase.kebab` | Change Case kebab | change-case |
| `extension.changeCase.lower` | Change Case lower | change-case |
| `extension.changeCase.lowerFirst` | Change Case lowerFirst | change-case |
| `extension.changeCase.no` | Change Case no | change-case |

*(Plus 9 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
_Optimized out-of-the-box with zero required configuration._

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob case <type> '<text>'
```

### 💡 Mobile Execution Details
- **Headless Action**: Converts strings between snake_case, camelCase, PascalCase, UPPERCASE, and lowercase.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob case snake 'HeroVisualBeat'
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when standardizing variable names, scene IDs, or filenames.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
