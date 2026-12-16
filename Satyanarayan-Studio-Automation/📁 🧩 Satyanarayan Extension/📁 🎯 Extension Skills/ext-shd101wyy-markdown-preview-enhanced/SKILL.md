---
name: ext-shd101wyy-markdown-preview-enhanced
description: %description%
version: 0.8.40
type: extension_parity_skill
author: shd101wyy
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ %displayName% — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Markdown Linter & Quality Checker  
> 📦 **Extension ID**: `shd101wyy.markdown-preview-enhanced` (v0.8.40)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `shd101wyy.markdown-preview-enhanced` |
| **Display Name** | `%displayName%` |
| **Publisher** | `shd101wyy` |
| **Version** | `v0.8.40` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob md <file>` |

---

## 📖 What This Extension Does
%description%

### 🌟 Key Highlights & Capabilities
- Markdown content** — rendered locally; never leaves your machine.
- Math (KaTeX/MathJax)** — typeset locally or via a CDN JavaScript library you configure (default: jsdelivr).
- Diagrams (Mermaid, Graphviz, Vega, WaveDrom, D2, TikZ)** — rendered locally using bundled or system-installed tools.
- PlantUML** — rendered via your own PlantUML server (`plantumlServer` config) or a local `.jar` file. Unless explicitly configured to use `kroki.io`, no diagram data is sent to any remote service.
- Image upload (imgur, sm.ms, qiniu)** — opt-in only. Requires you to manually trigger the upload and configure API credentials.
- Pandoc / ebook / PDF export** — uses locally installed tools; no data is uploaded.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `markdown-preview-enhanced.openGraphView` | %markdown-preview-enhanced.openGraphView.title% | %displayName% |
| `markdown-preview-enhanced.openPreviewToTheSide` | %markdown-preview-enhanced.openPreviewToTheSide.title% | %displayName% |
| `markdown-preview-enhanced.openPreview` | %markdown-preview-enhanced.openPreview.title% | %displayName% |
| `markdown-preview-enhanced.openLockedPreviewToTheSide` | %markdown-preview-enhanced.openLockedPreviewToTheSide.title% | %displayName% |
| `markdown-preview-enhanced.togglePreviewLock` | %markdown-preview-enhanced.togglePreviewLock.title% | %displayName% |
| `markdown-preview-enhanced.copyBlockReference` | %markdown-preview-enhanced.copyBlockReference.title% | %displayName% |
| `markdown-preview-enhanced.copyCurrentSourceRelativePath` | %markdown-preview-enhanced.copyCurrentSourceRelativePath.title% | %displayName% |
| `markdown-preview-enhanced.copyCurrentSourcePath` | %markdown-preview-enhanced.copyCurrentSourcePath.title% | %displayName% |

*(Plus 28 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `markdown-preview-enhanced.crossnoteServePort` | `number` | %markdown-preview-enhanced |
| `markdown-preview-enhanced.configPath` | `string` | %markdown-preview-enhanced |
| `markdown-preview-enhanced.markdownParser` | `string` | %markdown-preview-enhanced |
| `markdown-preview-enhanced.breakOnSingleNewLine` | `boolean` | %markdown-preview-enhanced |
| `markdown-preview-enhanced.scrollSync` | `boolean` | %markdown-preview-enhanced |
| `markdown-preview-enhanced.liveUpdate` | `boolean` | %markdown-preview-enhanced |

*(Supports 81 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob md <file>
```

### 💡 Mobile Execution Details
- **Headless Action**: Checks markdown files for heading spacing, trailing spaces, and formatted structure.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob md README.md
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when creating or editing documentation, guides, or reports.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
