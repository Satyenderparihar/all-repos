---
name: ext-mechatroner-rainbow-csv
description: Highlight CSV and TSV files, Run SQL-like queries
version: 3.24.1
type: extension_parity_skill
author: mechatroner
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Rainbow CSV — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Rainbow TSV/CSV Tabular Inspector  
> 📦 **Extension ID**: `mechatroner.rainbow-csv` (v3.24.1)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `mechatroner.rainbow-csv` |
| **Display Name** | `Rainbow CSV` |
| **Publisher** | `mechatroner` |
| **Version** | `v3.24.1` |
| **Categories** | `Data Science, Other, Programming Languages` |
| **Headless CLI Command** | `python studio.py mob tsv [file]` |

---

## 📖 What This Extension Does
Highlight CSV and TSV files, Run SQL-like queries

### 🌟 Key Highlights & Capabilities
- Highlights columns in CSV, TSV, semicolon, and pipe-separated files with distinct colors.
- Query, transform, and filter data using a built-in SQL-like language (RBQL).
- Augmented tracking of up to 3 columns of interest with auxiliary decorations.
- Align columns graphically or with extra spaces and Shrink (trim spaces from fields).
- Optional sticky header line.
- Provide info about column on hover.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `rainbow-csv.CSVLint` | CSV Lint | Rainbow CSV |
| `rainbow-csv.SetVirtualHeader` | Set virtual header | Rainbow CSV |
| `rainbow-csv.SetHeaderLine` | Set header line | Rainbow CSV |
| `rainbow-csv.SetCommentPrefix` | Set selection as comment prefix | Rainbow CSV |
| `rainbow-csv.RBQL` | RBQL Query | Rainbow CSV |
| `rainbow-csv.SetJoinTableName` | Set join table name for RBQL | Rainbow CSV |
| `rainbow-csv.ColumnEditBefore` | Column edit - Before | Rainbow CSV |
| `rainbow-csv.ColumnEditAfter` | Column edit - After | Rainbow CSV |

*(Plus 16 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `rainbow_csv.enable_sticky_header` | `boolean` | Enable sticky header line at the top |
| `rainbow_csv.enable_separator_autodetection` | `boolean` | Enable automatic content based separator autodetection |
| `rainbow_csv.autodetect_separators` | `array` | Enable automatic content-based separator autodetection for the sp |
| `rainbow_csv.autodetection_min_line_count` | `number` | Minimum number of non-comment lines in file for content-based aut |
| `rainbow_csv.highlight_rows` | `boolean` | Highlight rows with alternate background colors by default |
| `rainbow_csv.virtual_alignment_mode` | `string` | Virtual alignment based on VSCode inlay hints that doesn't change |

*(Supports 21 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob tsv [file]
```

### 💡 Mobile Execution Details
- **Headless Action**: Renders color-coded, border-aligned tabular representations of TSV and CSV files directly in Termux.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob tsv LINES.tsv
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when inspecting dialogue cues, word timings, or video scene manifests.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
