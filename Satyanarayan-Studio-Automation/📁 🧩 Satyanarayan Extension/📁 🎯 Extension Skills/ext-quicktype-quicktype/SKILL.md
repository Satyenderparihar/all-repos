---
name: ext-quicktype-quicktype
description: Copy JSON, paste as Go, TypeScript, C#, C++ and more.
version: 23.0.170
type: extension_parity_skill
author: quicktype
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Paste JSON as Code — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Paste JSON as Code Headless Automation  
> 📦 **Extension ID**: `quicktype.quicktype` (v23.0.170)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `quicktype.quicktype` |
| **Display Name** | `Paste JSON as Code` |
| **Publisher** | `quicktype` |
| **Version** | `v23.0.170` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob quicktype` |

---

## 📖 What This Extension Does
Copy JSON, paste as Go, TypeScript, C#, C++ and more.

### 🌟 Key Highlights & Capabilities
- Interactively generate types and (de-)serialization code from JSON, JSON Schema, and TypeScript
- Paste JSON/JSON Schema/TypeScript as code
- `quicktype.justTypes`: Generate only types, or also produce (de)serialization code when using "Open quicktype". When using "Paste", you can pick between the commands for "types" and "code", without having to set this option.
- `quicktype.inferMaps`, `quicktype.inferEnums`, `quicktype.inferDateTimes`, `quicktype.inferUuids`, `quicktype.inferBoolStrings`, `quicktype.inferIntegerStrings`: Tell quicktype whether it should try to infer those types from the input JSON. This is not a precise science, so sometimes the guess will be wrong, which is why you can turn them off through these options. Also, quicktype doesn't support dates, UUIDs and stringified integers/booleans in all target languages yet.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `quicktype.pasteJSONAsTypes` | Paste JSON as Types | Paste JSON as Code |
| `quicktype.pasteJSONAsTypesAndSerialization` | Paste JSON as Code | Paste JSON as Code |
| `quicktype.pasteJSONSchemaAsTypes` | Paste JSON Schema as Types | Paste JSON as Code |
| `quicktype.pasteJSONSchemaAsTypesAndSerialization` | Paste JSON Schema as Code | Paste JSON as Code |
| `quicktype.pasteTypeScriptAsTypesAndSerialization` | Paste TypeScript as Code | Paste JSON as Code |
| `quicktype.openForJSON` | Open quicktype for JSON | Paste JSON as Code |
| `quicktype.openForJSONSchema` | Open quicktype for JSON Schema | Paste JSON as Code |
| `quicktype.openForTypeScript` | Open quicktype for TypeScript | Paste JSON as Code |

*(Plus 1 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `quicktype.justTypes` | `boolean` | Produce only types; no (de-)serialization code |
| `quicktype.inferMaps` | `boolean` | Infer maps when object keys look like map keys |
| `quicktype.inferEnums` | `boolean` | Infer enums when there aren't many different string values |
| `quicktype.inferDateTimes` | `boolean` | Use date-time types for strings that look like date-times |
| `quicktype.inferUuids` | `boolean` | Use UUID types for strings that look like UUIDs |
| `quicktype.inferIntegerStrings` | `boolean` | Convert stringified integers into integers, and back |

*(Supports 7 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob quicktype
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Paste JSON as Code on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob quicktype
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Paste JSON as Code capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
