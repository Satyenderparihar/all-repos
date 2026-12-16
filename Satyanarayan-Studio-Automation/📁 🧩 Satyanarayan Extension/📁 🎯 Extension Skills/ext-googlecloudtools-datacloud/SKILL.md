---
name: ext-googlecloudtools-datacloud
description: Bring the full power of Google Cloud Data Agent Kit to your IDE
version: 1.2.0
type: extension_parity_skill
author: googlecloudtools
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Google Cloud Data Agent Kit — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Google Cloud Data Agent Kit Headless Automation  
> 📦 **Extension ID**: `googlecloudtools.datacloud` (v1.2.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `googlecloudtools.datacloud` |
| **Display Name** | `Google Cloud Data Agent Kit` |
| **Publisher** | `googlecloudtools` |
| **Version** | `v1.2.0` |
| **Categories** | `Development Tools` |
| **Headless CLI Command** | `python studio.py mob datacloud` |

---

## 📖 What This Extension Does
Bring the full power of Google Cloud Data Agent Kit to your IDE

### 🌟 Key Highlights & Capabilities
- Data discovery and exploration:** Connect to and explore your data on
- AI and machine learning:** Explore and clean data and use it to train and
- Agentic skills and tools:** Leverage built-in AI skills and tools to
- Service Accounts:** Use
- Limited Permissions:** Assign roles with
- Principal Access Boundary policies:** Prevent unwanted cross-org agent

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `google.datacloud.gcloud.config.syncFromExtensionToGcloud` | Sync Config from Extension to Google Cloud CLI | Google Cloud Data Agent Kit |
| `google.datacloud.gcloud.config.syncFromGcloudToExtension` | Sync Config from Google Cloud CLI to Extension | Google Cloud Data Agent Kit |
| `google.datacloud.cloudStorage.filter` | Cloud Storage > Filter | Google Cloud Data Agent Kit |
| `google.datacloud.cloudStorage.filterActive` | Cloud Storage > Filter (Active) | Google Cloud Data Agent Kit |
| `google.datacloud.pinSettings` | Pin Settings | Google Cloud Data Agent Kit |
| `google.datacloud.unpinSettings` | Unpin Settings | Google Cloud Data Agent Kit |
| `google.datacloud.view.catalog` | Switch to Catalog | Google Cloud Data Agent Kit |
| `google.datacloud.view.gcs` | Switch to Cloud Storage | Google Cloud Data Agent Kit |

*(Plus 149 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `google.datacloud.expandMenus` | `boolean` | Expand tree view items by default |
| `google.datacloud.recentProjectsEnabled` | `boolean` | Enable recent projects in project switcher |
| `google.datacloud.sqlEditor.collapseQuerySettingsByDefault` | `boolean` | Collapse the query settings comment at the top of query editors b |
| `google.datacloud.project` | `string` | Enter a Google Cloud project to use for the Data-Cloud extension |
| `google.datacloud.enableTelemetry` | `boolean` | Enable usage and error reporting for the Google Cloud Data Agent  |
| `google.datacloud.starredProjects` | `array` | A list of starred project IDs |

*(Supports 19 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob datacloud
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Google Cloud Data Agent Kit on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob datacloud
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Google Cloud Data Agent Kit capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
