---
name: ext-formulahendry-code-runner
description: Run C, C++, Java, JS, PHP, Python, Perl, Ruby, Go, Lua, Groovy, PowerShell, CMD, BASH, F#, C#, VBScript, TypeScript, CoffeeScript, Scala, Swift, Julia, Crystal, OCaml, R, AppleScript, Elixir, VB.NET, Clojure, Haxe, Obj-C, Rust, Racket, Scheme, AutoHotkey, AutoIt, Kotlin, Dart, Pascal, Haskell, Nim, D, Lisp, Kit, V, SCSS, Sass, CUDA, Less, Fortran, Ring, Standard ML, Zig, Mojo, Erlang, SPWN, Pkl, Gleam
version: 0.12.2
type: extension_parity_skill
author: formulahendry
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Code Runner — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Headless Pipeline & Script Runner  
> 📦 **Extension ID**: `formulahendry.code-runner` (v0.12.2)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `formulahendry.code-runner` |
| **Display Name** | `Code Runner` |
| **Publisher** | `formulahendry` |
| **Version** | `v0.12.2` |
| **Categories** | `Programming Languages, Other` |
| **Headless CLI Command** | `python studio.py mob run` |

---

## 📖 What This Extension Does
Run C, C++, Java, JS, PHP, Python, Perl, Ruby, Go, Lua, Groovy, PowerShell, CMD, BASH, F#, C#, VBScript, TypeScript, CoffeeScript, Scala, Swift, Julia, Crystal, OCaml, R, AppleScript, Elixir, VB.NET, Clojure, Haxe, Obj-C, Rust, Racket, Scheme, AutoHotkey, AutoIt, Kotlin, Dart, Pascal, Haskell, Nim, D, Lisp, Kit, V, SCSS, Sass, CUDA, Less, Fortran, Ring, Standard ML, Zig, Mojo, Erlang, SPWN, Pkl, Gleam

### 🌟 Key Highlights & Capabilities
- Run code file of current active Text Editor
- Run code file through context menu of file explorer
- Run selected code snippet in Text Editor
- Run code per Shebang
- Run code per filename glob
- Run custom command

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `code-runner.run` | Run Code | Code Runner |
| `code-runner.runCustomCommand` | Run Custom Command | Code Runner |
| `code-runner.runByLanguage` | Run By Language | Code Runner |
| `code-runner.stop` | Stop Code Run | Code Runner |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `code-runner.executorMapByGlob` | `object` | Set the executor by glob |
| `code-runner.executorMap` | `object` | Set the executor of each language |
| `code-runner.executorMapByFileExtension` | `object` | Set the executor of each file extension |
| `code-runner.customCommand` | `string` | Set the custom command to run |
| `code-runner.languageIdToFileExtensionMap` | `object` | Set the mapping of languageId to file extension |
| `code-runner.defaultLanguage` | `string` | Set the default language to run |

*(Supports 23 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob run
```

### 💡 Mobile Execution Details
- **Headless Action**: Runs full video production pipelines or standalone Python scripts with auto error trapping.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob run
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered to execute scripts, tests, or render pipelines.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
