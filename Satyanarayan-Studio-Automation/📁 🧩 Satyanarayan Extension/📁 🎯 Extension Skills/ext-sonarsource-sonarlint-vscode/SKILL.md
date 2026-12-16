---
name: ext-sonarsource-sonarlint-vscode
description: Advanced linter to detect & fix coding issues locally in JS/TS, Python, Java, C#, C/C++, Go, PHP.  Use with SonarQube (Server, Cloud) for optimal team performance.
version: 6.2.0
type: extension_parity_skill
author: SonarSource
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ SonarQube for IDE — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Autonomous Bug Hunter & AST Error Lens  
> 📦 **Extension ID**: `sonarsource.sonarlint-vscode` (v6.2.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `sonarsource.sonarlint-vscode` |
| **Display Name** | `SonarQube for IDE` |
| **Publisher** | `SonarSource` |
| **Version** | `v6.2.0` |
| **Categories** | `Linters, Education, Programming Languages, Notebooks, AI` |
| **Headless CLI Command** | `python studio.py mob doctor` |

---

## 📖 What This Extension Does
Advanced linter to detect & fix coding issues locally in JS/TS, Python, Java, C#, C/C++, Go, PHP.  Use with SonarQube (Server, Cloud) for optimal team performance.

### 🌟 Key Highlights & Capabilities
- SonarQube for IDE by [Sonar](https://www.sonarsource.com/) is a free, sophisticated static analysis tool that enhances your code quality and security. Analyze your code early—as you write or generate it. Local analysis automatically identifies quality and security issues in real-time, even with AI-generated code. Fix issues found using QuickFix or the AI CodeFix feature, before pushing to your SCM. This ensures your code meets your quality standards and is safe for running in production.
- Understand the "why" behind issues with detailed contextual information, turning SonarQube for IDE into your personal coding tutor, and levelling up your coding skills.
- Connect to [SonarQube Server](https://www.sonarsource.com/products/sonarqube/) or [SonarQube Cloud](https://www.sonarsource.com/products/sonarcloud/) (you can create a [free SonarQube Cloud account](https://www.sonarsource.com/products/sonarcloud/signup/) to get started), to create a powerful, unified code quality platform for your team, throughout the software development lifecycle. [This connection](https://docs.sonarsource.com/sonarqube-for-vs-code/connect-your-ide/connected-mode/) enables sharing of consistent language rulesets and project settings, and unlocks analysis of deeply hidden security issues, fostering collaboration and code uniformity. Additionally, Connected Mode unlocks analysis of languages such as COBOL, Apex, PL/SQL, T-SQL, Ansible, Shell, Azure Pipelines, and Rust.
- SonarQube for IDE is the only extension you need in VS Code for ensuring both code quality and security. It supports a wide range of languages, including C, C++, Java, Go, Rust, JavaScript, TypeScript, Python, C#, HTML, CSS, PHP, Kubernetes, Docker and PL/SQL. Refer to our documentation for the complete list of supported languages, rules, and secret detection capabilities.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `SonarLint.ShowSonarLintOutput` | Show SonarQube for IDE Output | SonarQube |
| `SonarLint.ReopenLocalIssues` | Reopen Local Issues for current file | SonarQube |
| `SonarLint.AnalyseOpenFile` | Analyze Current File with SonarQube | SonarQube |
| `SonarLint.AnalyzeVCSChangedFiles` | Analyze Changed Files with SonarQube | SonarQube |
| `SonarLint.ConfigureCompilationDatabase` | Configure the compilation database for C and C++ analysis | SonarQube |
| `SonarLint.UserRefreshAIAgentsConfiguration` | Refresh | SonarQube |
| `SonarLint.OpenAIAgentsConfigurationDoc` | Open AI Agents Configuration Documentation | SonarQube |
| `SonarLint.AutoBindWorkspaceFolders` | Bind all workspace folders to SonarQube (Server, Cloud) | SonarQube |

*(Plus 48 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `sonarlint.connectedMode.servers` | `array` | Configure one or more connection(s) to SonarQube (Server, Cloud) |
| `sonarlint.connectedMode.connections.sonarqube` | `array` | Connect SonarQube for IDE to SonarQube Server to apply the same c |
| `sonarlint.connectedMode.connections.sonarcloud` | `array` | Connect SonarQube for IDE to SonarQube Cloud to apply the same co |
| `sonarlint.connectedMode.project` | `any` | Bind the current workspace folder to a [SonarQube Server](command |
| `sonarlint.automaticAnalysis` | `boolean` | Enable or disable on-the-fly analysis of files you work on |
| `sonarlint.ideLabsEnabled` | `boolean` | Enable or disable [**SonarQube for IDE Labs**](command:SonarQube |

*(Supports 18 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob doctor
```

### 💡 Mobile Execution Details
- **Headless Action**: Parses syntax AST trees across all .py, .json, and .tsv files, highlighting errors directly in terminal.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob doctor
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered before any video render or git commit to prevent runtime failures.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
