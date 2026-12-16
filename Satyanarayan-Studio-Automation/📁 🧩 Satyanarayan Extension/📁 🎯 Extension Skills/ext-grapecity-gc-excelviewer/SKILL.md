---
name: ext-grapecity-gc-excelviewer
description: Edit Excel spreadsheets and CSV files in Visual Studio Code and VS Code for the Web.
version: 4.2.58
type: extension_parity_skill
author: GrapeCity
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Excel Viewer — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Rainbow TSV/CSV Tabular Inspector  
> 📦 **Extension ID**: `grapecity.gc-excelviewer` (v4.2.58)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `grapecity.gc-excelviewer` |
| **Display Name** | `Excel Viewer` |
| **Publisher** | `GrapeCity` |
| **Version** | `v4.2.58` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob tsv [file]` |

---

## 📖 What This Extension Does
Edit Excel spreadsheets and CSV files in Visual Studio Code and VS Code for the Web.

### 🌟 Key Highlights & Capabilities
- `csv-preview.separator`
- `csv-preview.quoteMark`
- `csv-preview.commentCharacter`
- [About Wijmo](http://www.grapecity.com/wijmo)
- [FlexGrid API](http://www.grapecity.com/wijmo/api/classes/wijmo_grid.flexgrid.html)
- [FlexSheet API](http://www.grapecity.com/wijmo/api/classes/wijmo_grid_sheet.flexsheet.html)

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `csv.preview` | Open Preview | CSV |
| `excel.preview` | Open Preview | Excel |
| `csv.clearState` | Clear Preview State | CSV |
| `csv.refresh` | Refresh | CSV |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `csv-preview.separator` | `string` | Specifies the separator used in a CSV file (normally , but also ; |
| `csv-preview.quoteMark` | `string` | Specifies the optional character used to surround individual valu |
| `csv-preview.hasHeaders` | `boolean` | Specifies whether the first row in a CSV file represents column h |
| `csv-preview.capitalizeHeaders` | `boolean` | Specifies whether column headers in CSV files are capitalized |
| `csv-preview.resizeColumns` | `string` | Specifies whether columns are automatically resized to fit the da |
| `csv-preview.lineNumbers` | `string` | Specifies whether to display line numbers for CSV files |

*(Supports 11 total configurable settings in `.vscode/settings.json`)*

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
