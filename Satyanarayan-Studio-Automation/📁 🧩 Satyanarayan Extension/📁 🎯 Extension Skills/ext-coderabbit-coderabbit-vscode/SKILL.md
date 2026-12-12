---
name: ext-coderabbit-coderabbit-vscode
description: Free AI code reviews that run directly in VS Code / Antigravity IDE. Review each commit immediately without waiting for PR to be raised. Catch more bugs and ship code faster.
version: 0.26.2
type: extension_parity_skill
author: coderabbit
removable: true
created_at: 2026-11-10T12:30:00+05:30
---

# ⚡ CodeRabbit — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Real-Time Pre-Commit AI & Security Code Reviewer  
> 📦 **Extension ID**: `coderabbit.coderabbit-vscode` (v0.26.2)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `coderabbit.coderabbit-vscode` |
| **Display Name** | `CodeRabbit` |
| **Publisher** | `coderabbit` |
| **Version** | `v0.26.2` |
| **Open VSX / Source** | `https://open-vsx.org/api/coderabbit/coderabbit-vscode` |
| **Headless CLI Command** | `python studio.py mob review` |

---

## 📖 What This Extension Does
Free AI code reviews that run directly in VS Code, Cursor, Windsurf, and Antigravity IDE. Review uncommitted changes immediately before committing to catch bugs, race conditions, security flaws, and hardcoded secrets early.

### 🌟 Key Highlights & Capabilities
- **Line-by-line IDE Reviews**: Instant review feedback on uncommitted changes before committing.
- **Fix with AI Handoff**: One-click hand-off (`coderabbit-vscode.handoffToAgent`) to Native Agent, Cline, Roo Code, Claude Code, or Codex CLI.
- **Rule-Aware**: Automatically reads repo rules (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`).

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, CodeRabbit runs directly via sidebar UI and Command Palette (`Cmd+Shift+P` / `Ctrl+Shift+P`).

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `coderabbit-vscode.initiateReview` | Start Review | CodeRabbit |
| `coderabbit-vscode.applySuggestion` | Apply suggested change | CodeRabbit |
| `coderabbit-vscode.applyDiff` | Apply suggested diff | CodeRabbit |
| `coderabbit-vscode.handoffToAgent` | Fix with AI | CodeRabbit |
| `coderabbit-vscode.cleanupReviews` | Cleanup previous reviews | CodeRabbit |
| `coderabbit-vscode.setupCliAndSkills` | Set up CLI and skills | CodeRabbit |
| `coderabbit-vscode.showHistory` | Review History | CodeRabbit |
| `coderabbit-vscode.showSettings` | Settings | CodeRabbit |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `coderabbit.agentType` | `string` | Coding agent handoff target (`Native`, `Claude Code`, `Roo`, `Cline`) |
| `coderabbit.autoReviewMode` | `string` | Automatic review mode on uncommitted/staged changes |
| `coderabbit.respectGitIgnore` | `boolean` | Ignore files matching `.gitignore` |
| `coderabbit.completionNotifications` | `boolean` | Notify when review completes |
| `coderabbit.reviewCompletionSound` | `boolean` | Play sound upon completion |
| `coderabbit.autoStartTask` | `boolean` | Auto-start handed-off agent task |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where the IDE GUI is not open, `mobile_bullet_engine.py` performs real-time pre-commit security, AST syntax, merge-conflict, and root-litter checks cleanly before committing.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob review
```

### 💡 Mobile Execution Details
- **Headless Action**: Scans `git diff HEAD` (or `--staged`), changed `.py` ASTs, `.json` schemas, secret patterns, conflict markers, and root-litter rules.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob review --staged
  ```
- **Resource Footprint**: Consumes <20MB RAM, runs in <1 second cleanly in Termux.

---

## 🎯 Directorial & Studio Automation Rules

1. **Pre-Commit Security Gate**:
   - Run `python studio.py mob review` before committing to block accidental API key leaks (`CARTESIA_API_KEY`, tokens, passwords) or broken Python/JSON syntax.
2. **100% Cross-Platform Parity**:
   - Shares repository standards (`GEMINI.md` / `.vscode/settings.json`) across Desktop Antigravity IDE and Termux CLI.
