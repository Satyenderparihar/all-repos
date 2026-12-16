---
name: ext-alexj11324-ralph-loop-for-antigravity-updated
description: Autonomous Ralph Loop methodology for Antigravity IDE with smart PRD/TASKS file auto-detection, crash auto-reconnect, latest model fallbacks, and backpressure verification.
version: 0.7.43
type: extension_parity_skill
author: alexj11324
removable: true
created_at: 2026-11-10T12:30:00+05:30
---

# ⚡ Ralph Loop for Antigravity (Updated) — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Persistent Multi-Iteration Goal Loop & Crash-Recovery Executor  
> 📦 **Extension ID**: `alexj11324.ralph-loop-for-antigravity-updated` (v0.7.43)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `alexj11324.ralph-loop-for-antigravity-updated` |
| **Display Name** | `Ralph Loop for Antigravity (Updated)` |
| **Publisher / Base** | `alexj11324` (fork of `abhishekbhakat/ralph-loop-for-antigravity`) |
| **Version** | `v0.7.43` |
| **Open VSX** | `https://open-vsx.org/api/alexj11324/ralph-loop-for-antigravity-updated` |
| **Headless CLI Command** | `python studio.py mob ralph` |

---

## 📖 What This Extension Does
Runs AI agents in autonomous, fresh-context loops using disk-backed memory (`PRD.md` + `progress.txt`) until every task is completed cleanly — preventing context window degradation and recovering from server crashes or disconnects.

### 🌟 Key Highlights & Capabilities
- **Smart File Auto-Detection**: Auto-discovers `PRD.md`, `TASKS.md`, `TODO.md`, `PROMPT.md`, `SPEC.md`, and `progress.txt`.
- **Crash Auto-Reconnect (`-r`)**: Exponential backoff recovery and persistent session state across restarts.
- **Model Fallback Support**: Switches cleanly across Claude / Gemini Pro / Flash model configurations without manual babysitting.
- **Backpressure Gates**: Verifies lint, tests, and build commands before marking an iteration finished.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside **Antigravity IDE**, open the Ralph Loop sidebar from the Activity Bar, point it at `docs/tasks/PRD.md`, configure max iterations, and press Start.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `ralph.start` | Start Ralph Loop | Ralph Loop |
| `ralph.stop` | Stop Ralph Loop | Ralph Loop |
| `ralph.pause` | Pause Ralph Loop | Ralph Loop |
| `ralph.emergency` | Emergency Stop | Ralph Loop |
| `ralph.selectTaskFile` | Select PRD / Task File | Ralph Loop |
| `ralph.configureIterations` | Configure Max Iterations | Ralph Loop |
| `ralph.setConfigMode` | Set Execution Mode | Ralph Loop |
| `ralph.setConfigModel` | Set AI Model / Fallback | Ralph Loop |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `ralphLoop.maxIterations` | `number` | Maximum autonomous loop iterations before stopping |
| `ralphLoop.taskFile` | `string` | Path to read-only task specification (`docs/tasks/PRD.md`) |
| `ralphLoop.progressFile` | `string` | Path to append-only completion log (`docs/tasks/progress.txt`) |
| `ralphLoop.promptFile` | `string` | Optional custom instructions file |
| `ralphLoop.defaultModel` | `string` | Preferred model for loop sessions |
| `ralphLoop.enabledBackpressure` | `boolean` | Enforce test/lint verification gates before exit |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On Android Termux or headless sessions, `mobile_bullet_engine.py` tracks workspace PRD checklists, reads `progress.txt`, and executes AST + CodeRabbit backpressure verification gates.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob ralph status
```

### 💡 Mobile Execution Details
- **Initialize PRD & Progress Log**: `python studio.py mob ralph init`
- **Run Backpressure Verification Gate**: `python studio.py mob ralph check`
- **Slash Alternative in Antigravity CLI**: Use `/goal` for long-running unattended autonomous loops.

---

## 🎯 Directorial & Studio Automation Rules

1. **Read-Only Spec Discipline**:
   - Keep `PRD.md` specs immutable while appending verifiable milestones to `progress.txt`.
2. **Mandatory Backpressure Gate**:
   - Never declare a loop milestone finished until `python studio.py mob ralph check` passes cleanly.
