---
name: ext-redhat-vscode-yaml
description: YAML Language Support by Red Hat, with built-in Kubernetes syntax support
version: 2.0.0
type: extension_parity_skill
author: redhat
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ YAML — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: YAML Headless Automation  
> 📦 **Extension ID**: `redhat.vscode-yaml` (v2.0.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `redhat.vscode-yaml` |
| **Display Name** | `YAML` |
| **Publisher** | `redhat` |
| **Version** | `v2.0.0` |
| **Categories** | `Programming Languages, Linters, Snippets, Formatters` |
| **Headless CLI Command** | `python studio.py mob vscode-yaml` |

---

## 📖 What This Extension Does
YAML Language Support by Red Hat, with built-in Kubernetes syntax support

### 🌟 Key Highlights & Capabilities
- Detects whether the entire file is valid YAML
- Reports diagnostics such as:
- Node is not found
- Node has an invalid key node type
- Node has an invalid type
- Node is not a valid child node

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
_Runs automatically as an inline background service with zero manual commands needed._

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `redhat.telemetry.enabled` | `boolean` | Enable usage data and errors to be sent to Red Hat servers |
| `yaml.yamlVersion` | `string` | Default YAML spec version |
| `yaml.trace.server` | `string` | Traces the communication between VSCode and the YAML language ser |
| `yaml.schemas` | `object` | Associate schemas to YAML files in the current workspace |
| `yaml.disableSchemaDetection` | `any` | Disable schema detection for YAML files matching the configured g |
| `yaml.kubernetesCRDStore.enable` | `boolean` | Enable/disable validation of Kubernetes custom resources using sc |

*(Supports 30 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob vscode-yaml
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for YAML on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob vscode-yaml
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when YAML capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
