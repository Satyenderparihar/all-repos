---
name: mobile-bullet-autonomous-engine
description: Universal Mobile & PC Autonomous Extension Engine for Satyanarayan Studio. Replicates 100+ Antigravity IDE extensions in 100% Pure Python CLI automation for Android Termux and Mobile CLI environments.
---

# 📱 Mobile Bullet Autonomous Engine — IDE Extensions Without An IDE

## Overview
When working on **Android Mobile (Termux)**, graphical IDEs cannot run. This skill provides **100% CLI and Pure Python parity** for all major IDE extensions so that you can run complete automation on phone or desktop with zero GUI dependencies.

```text
+-------------------------------------------------------------------------------+
|                       ANTIGRAVITY IDE (DESKTOP GUI)                           |
|  [ErrorLens] [Prettier] [Ruff] [RainbowCSV] [GitLens] [ResourceMonitor]       |
+---------------------------------------+---------------------------------------+
                                        |  1:1 Pure Python CLI Port
                                        v
+-------------------------------------------------------------------------------+
|                    📱 MOBILE BULLET ENGINE (ANDROID TERMUX & CLI)             |
|                 python3 studio.py mob <doctor|format|res|tsv|tokens>          |
+-------------------------------------------------------------------------------+
```

---

## 🛠️ Mobile CLI Commands Mapping (1:1 Extension Equivalents)

| IDE Extension | Mobile CLI Command | What It Does on Phone / Termux |
|---|---|---|
| **`usernamehw.errorlens`** | `python3 studio.py mob doctor` | Scans all `.py`, `.json`, `.tsv` files and outputs exact inline syntax/schema errors. |
| **`charliermarsh.ruff`** | `python3 studio.py mob format` | Auto-fixes syntax, organizes imports, and normalizes indentation on mobile. |
| **`esbenp.prettier-vscode`** | `python3 studio.py mob format` | Pretty-prints JSON files, cleans up code structure. |
| **`shardulm94.trailing-spaces`**| `python3 studio.py mob format` | Deletes trailing whitespace from every project file in 1 second. |
| **`mechatroner.rainbow-csv`** | `python3 studio.py mob tsv` | Renders `LINES.tsv` / `cues.tsv` as clean, aligned ASCII tables in Termux. |
| **`mutantdino.resourcemonitor`**| `python3 studio.py mob monitor`| Reads `/proc/meminfo`, disk free space, and CPU load avg to prevent phone crashes. |
| **`aaronmarks.vscode-tiktoken`**| `python3 studio.py mob tokens <f>` | Accurately counts prompt tokens and Cartesia TTS quota before sending. |
| **`wmaurer.change-case`** | `python3 studio.py mob case <m>` | Converts text between `snake_case`, `camelCase`, and `UPPERCASE`. |
| **`pucelle.run-on-save`** | `python3 studio.py sync` | Automatically syncs changes across phone storage and GitHub on exit. |

---

## 🚀 How to Use on Android (Termux)

1. **Auto-diagnose and fix broken scripts:**
   ```bash
   python3 studio.py mob doctor
   ```
2. **Clean trailing spaces & auto-format configs:**
   ```bash
   python3 studio.py mob format
   ```
3. **Inspect your spoken script in tabular view:**
   ```bash
   python3 studio.py mob tsv LINES.tsv
   ```
4. **Check system RAM & prevent Termux OOM crashes:**
   ```bash
   python3 studio.py mob monitor
   ```
5. **Estimate token usage before calling AI APIs:**
   ```bash
   python3 studio.py mob tokens PROMPTS.md
   ```

---

## 🛡️ Production Standards
- **Zero GUI Dependency**: Never imports `tkinter`, `matplotlib`, or graphical libraries.
- **Pure Standard Library**: Runs on Python 3.8+ using pure `os`, `sys`, `json`, `re`, `shutil`.
- **Termux Battery Friendly**: Zero ongoing background polling; executes in < 0.2s.
