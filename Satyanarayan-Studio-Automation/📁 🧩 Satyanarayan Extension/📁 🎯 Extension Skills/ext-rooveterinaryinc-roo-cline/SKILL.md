---
name: ext-rooveterinaryinc-roo-cline
description: A whole dev team of AI agents in your editor with automatic multi-model switching and MCP tool execution.
version: 3.54.0
type: extension_parity_skill
author: RooVeterinaryInc
removable: true
created_at: 2026-11-10T12:30:00+05:30
---

# ⚡ Roo Code (`RooVeterinaryInc.roo-cline`) — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Multi-Model Auto-Switching Coding Agent Team  
> 📦 **Extension ID**: `rooveterinaryinc.roo-cline` (v3.54.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `rooveterinaryinc.roo-cline` |
| **Display Name** | `Roo Code` |
| **Publisher** | `RooVeterinaryInc` |
| **Version** | `v3.54.0` |
| **Categories** | `AI, Chat, Programming Languages, Education, Snippets, Testing` |
| **Headless CLI Command** | `python studio.py mob agent roo-cline` |

---

## 📖 What This Extension Does
A whole dev team of autonomous AI agents inside your editor (Code, Architect, Ask, Debug, and Custom Modes) with multiple LLM provider profiles — allowing automatic switching to backup models when one provider/model hits quota or rate limits.

### 🌟 Key Highlights & Capabilities
- Generate, refactor, and debug multi-file codebases directly from natural language.
- **Multi-Model Provider Profiles**: Configure OpenRouter, Gemini, Anthropic, OpenAI, and local endpoints for zero-downtime model switching when rate-limited.
- Full terminal command execution, browser actions, and MCP server integration.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside **Antigravity IDE**, switch between Architect/Code/Debug modes and bind secondary API profiles in `.vscode/settings.json` / Roo Code Settings.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `roo-cline.plusButtonClicked` | New Task | Roo Code |
| `roo-cline.historyButtonClicked` | Task History | Roo Code |
| `roo-cline.popoutButtonClicked` | Open in Editor | Roo Code |
| `roo-cline.settingsButtonClicked` | Open Settings | Roo Code |
| `roo-cline.openInNewTab` | Open in New Tab | Roo Code |
| `roo-cline.explainCode` | Explain Code | Roo Code |
| `roo-cline.fixCode` | Fix Code | Roo Code |
| `roo-cline.improveCode` | Improve Code | Roo Code |

*(Plus additional context-menu & Agent commands via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `roo-cline.allowedCommands` | `array` | Commands auto-approved for agent execution |
| `roo-cline.deniedCommands` | `array` | Commands blocked from auto-execution |
| `roo-cline.commandExecutionTimeout` | `number` | Timeout in seconds for running shell commands |
| `roo-cline.commandTimeoutAllowlist` | `array` | Commands allowed to exceed default timeout |
| `roo-cline.preventCompletionWithOpenTodos` | `boolean` | Block finishing while TODO checklist items remain open |
| `roo-cline.vsCodeLmModelSelector` | `object` | Language model selector & fallback preferences |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux), `mobile_bullet_engine.py` dispatches headless Roo Code agent checks and audits active multi-model API fallback chains.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob agent roo-cline
```

### 💡 Mobile Execution Details
- **Headless Action**: Audits available multi-model providers (`Gemini`, `OpenRouter`, `Anthropic`, `OpenAI`, `Antigravity Local Session`) and prepares headless dispatch.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob agent roo-cline
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops.

---

## 🎯 Directorial & Studio Automation Rules

1. **Quota Failover Readiness**:
   - Configure at least two provider profiles (e.g., Gemini + OpenRouter/Claude) so coding sessions never halt when one model quota expires.
2. **Prevent Incomplete Exits**:
   - Keep `roo-cline.preventCompletionWithOpenTodos` enabled in `.vscode/settings.json`.
