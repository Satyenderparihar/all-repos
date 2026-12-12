---
name: ext-rangav-vscode-thunder-client
description: Lightweight Rest API Client for VS Code
version: 3.2.4
type: extension_parity_skill
author: rangav
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Thunder Client — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Headless REST API Client & Inspector  
> 📦 **Extension ID**: `rangav.vscode-thunder-client` (v3.2.4)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `rangav.vscode-thunder-client` |
| **Display Name** | `Thunder Client` |
| **Publisher** | `rangav` |
| **Version** | `v3.2.4` |
| **Categories** | `Programming Languages, Snippets, Testing` |
| **Headless CLI Command** | `python studio.py mob api <url>` |

---

## 📖 What This Extension Does
Lightweight Rest API Client for VS Code

### 🌟 Key Highlights & Capabilities
- Featured on [Product Hunt](https://www.producthunt.com/posts/thunder-client)
- Featured in the "20 Fan Favorite Extensions" for [VS Code](https://www.youtube.com/watch?v=mI5My0cBTv4)
- Website - [www.thunderclient.com](https://www.thunderclient.com)
- Documentation: [docs.thunderclient.com](https://docs.thunderclient.com)
- Support: [github.com/rangav/thunder-client-support](https://github.com/rangav/thunder-client-support)
- Read Launch Blog Post on [Medium](https://rangav.medium.com/thunder-client-alternative-to-postman-68ee0c9486d6)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `thunder-client.new-request` | New Request | Thunder Client |
| `thunder-client.run-last-request` | Run Last Request | Thunder Client |
| `thunder-client.change-env` | Change Environment | Thunder Client |
| `thunder-client.reload-sidebar` | Reload Data | Thunder Client |
| `thunder-client.open-settings` | Extension Settings | Thunder Client |
| `thunder-client.clear-vault-cache` | Clear Secrets Cache | Thunder Client |
| `thunder-client.open-docs` | Documentation | Thunder Client |
| `thunder-client.release-notes` | Release Notes | Thunder Client |

*(Plus 12 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `thunder-client.httpLibrary` | `string` | The http library to use to send API requests |
| `thunder-client.saveToWorkspace` | `boolean` | [[Subscription Required](https://www |
| `thunder-client.workspaceRelativePath` | `string` | [[Subscription Required](https://www |
| `thunder-client.multiRootWorkspaceName` | `string` | [[Subscription Required](https://www |
| `thunder-client.customLocation` | `string` | [[Subscription Required](https://www |
| `thunder-client.customMethods` | `string` | Please enter Http Methods separated by comma e |

*(Supports 32 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob api <url>
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes HTTP/HTTPS requests and prints response code, latency, headers, and formatted JSON body.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob api https://api.cartesia.ai/voices
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered to test API connectivity, verify webhooks, or inspect cloud services.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
