---
name: ext-humao-rest-client
description: REST Client for Visual Studio Code
version: 0.25.0
type: extension_parity_skill
author: humao
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ REST Client — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Headless REST API Client & Inspector  
> 📦 **Extension ID**: `humao.rest-client` (v0.25.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `humao.rest-client` |
| **Display Name** | `REST Client` |
| **Publisher** | `humao` |
| **Version** | `v0.25.0` |
| **Categories** | `Other, Snippets, Linters, Programming Languages` |
| **Headless CLI Command** | `python studio.py mob api <url>` |

---

## 📖 What This Extension Does
REST Client for Visual Studio Code

### 🌟 Key Highlights & Capabilities
- Send/Cancel/Rerun __HTTP request__ in editor and view response in a separate pane with syntax highlight
- Send __GraphQL query__ and author __GraphQL variables__ in editor
- Send __cURL command__ in editor and copy HTTP request as `cURL command`
- Auto save and view/clear request history
- Compose _MULTIPLE_ requests in a single file (separated by `###` delimiter)
- View image response directly in pane

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `rest-client.request` | Send Request | Rest Client |
| `rest-client.rerun-last-request` | Rerun Last Request | Rest Client |
| `rest-client.cancel-request` | Cancel Request | Rest Client |
| `rest-client.switch-environment` | Switch Environment | Rest Client |
| `rest-client.history` | View Request History | Rest Client |
| `rest-client.clear-history` | Clear Request History | Rest Client |
| `rest-client.save-response` | Save Full Response | Rest Client |
| `rest-client.save-response-body` | Save Response Body | Rest Client |

*(Plus 7 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `rest-client.followredirect` | `boolean` | Follow HTTP 3xx responses as redirects |
| `rest-client.defaultHeaders` | `object` | If particular headers are omitted in request headers, these will  |
| `rest-client.timeoutinmilliseconds` | `integer` | Timeout in milliseconds |
| `rest-client.showResponseInDifferentTab` | `boolean` | Show response in different tab |
| `rest-client.requestNameAsResponseTabTitle` | `boolean` | Show request name as the response tab title |
| `rest-client.rememberCookiesForSubsequentRequests` | `boolean` | Remember cookies for subsequent requests |

*(Supports 29 total configurable settings in `.vscode/settings.json`)*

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
