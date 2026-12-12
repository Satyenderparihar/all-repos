---
name: ext-sourcegraph-cody-ai
description: Sourcegraph’s AI code assistant goes beyond individual dev productivity, helping enterprises achieve consistency and quality at scale with AI. & codebase context to help you write code faster. Cody brings you autocomplete, chat, and commands, so you can generate code, write unit tests, create docs, and explain complex code using AI. Choose from the best LLMs, including GPT-4o and Claude Sonnet 4.
version: 1.156.0
type: extension_parity_skill
author: sourcegraph
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Cody: AI Code Assistant — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Deep Repository Comprehension Agent  
> 📦 **Extension ID**: `sourcegraph.cody-ai` (v1.156.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `sourcegraph.cody-ai` |
| **Display Name** | `Cody: AI Code Assistant` |
| **Publisher** | `sourcegraph` |
| **Version** | `v1.156.0` |
| **Categories** | `AI, Chat, Programming Languages, Machine Learning, Snippets, Education` |
| **Headless CLI Command** | `python studio.py mob agent cody` |

---

## 📖 What This Extension Does
Sourcegraph’s AI code assistant goes beyond individual dev productivity, helping enterprises achieve consistency and quality at scale with AI. & codebase context to help you write code faster. Cody brings you autocomplete, chat, and commands, so you can generate code, write unit tests, create docs, and explain complex code using AI. Choose from the best LLMs, including GPT-4o and Claude Sonnet 4.

### 🌟 Key Highlights & Capabilities
- "How is our app's secret storage implemented on Linux?"
- "Where is the CI config for the web integration tests?"
- "Write a new GraphQL resolver for the AuditLog"
- "Why is the UserConnectionResolver giving an "unknown user" error, and how do I fix it?"
- "Add helpful debug log statements"
- "Make this work" _(seriously, it often works—try it!)_

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `cody.feedback` | Feedback | Cody |
| `cody.command.autoedit.open-debug-panel` | Debug Auto-Edit | Cody |
| `cody.command.explain-output` | Ask Cody to Explain | Cody Command |
| `cody.command.edit-code` | Edit Code | Cody Command |
| `cody.command.explain-code` | Explain Code | Cody Command |
| `cody.command.unit-tests` | Generate Unit Tests | Cody Command |
| `cody.command.document-code` | Document Code | Cody Command |
| `cody.command.smell-code` | Find Code Smells | Cody Command |

*(Plus 52 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `cody.serverEndpoint` | `string` | URL to the Sourcegraph instance |
| `cody.codebase` | `string` | A Git repository URL to use instead of allowing Cody to infer the |
| `cody.customHeaders` | `object` | Adds custom HTTP headers to all network requests to the Sourcegra |
| `cody.suggestions.mode` | `string` | Controls the suggestion mode for Cody |
| `cody.autocomplete.triggerDelay` | `number` | The trigger delay ensures a minimum wait time before showing auto |
| `cody.autocomplete.languages` | `object` | Enables or disables code autocompletions for specified [language  |

*(Supports 33 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob agent cody
```

### 💡 Mobile Execution Details
- **Headless Action**: Searches and indexes multi-file repositories for rapid context retrieval and architecture auditing.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob agent cody --query 'Where is the layout slot engine defined?'
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered for complex cross-module questions and codebase deep dives.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
