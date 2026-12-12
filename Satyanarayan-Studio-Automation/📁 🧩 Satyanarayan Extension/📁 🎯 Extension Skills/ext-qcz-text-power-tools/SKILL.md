---
name: ext-qcz-text-power-tools
description: All-in-one solution with 240+ commands for text manipulation: filter lines (grep), remove lines, insert number sequences and GUIDs, sorting, change case, converting numbers, generating fake data and more. Great for finding information in logs.
version: 1.51.0
type: extension_parity_skill
author: qcz
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Text Power Tools — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Fuzzy Text & Codebase Search Engine  
> 📦 **Extension ID**: `qcz.text-power-tools` (v1.51.0)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `qcz.text-power-tools` |
| **Display Name** | `Text Power Tools` |
| **Publisher** | `qcz` |
| **Version** | `v1.51.0` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob search <term>` |

---

## 📖 What This Extension Does
All-in-one solution with 240+ commands for text manipulation: filter lines (grep), remove lines, insert number sequences and GUIDs, sorting, change case, converting numbers, generating fake data and more. Great for finding information in logs.

### 🌟 Key Highlights & Capabilities
- OpenVSX:** https://open-vsx.org/extension/qcz/text-power-tools
- Filter lines using strings or regular expressions (grep like experience):** Filter line commands take an input – a raw text, a regular expression or the selected text – and filter – exclude or include – the selected lines using that input. It works like the `grep` command but inside VS Code.
- Protip:* The command provides a history feature with the last 10 filter texts available to use immediately.
- Protip:* Filter commands can project the results to a new editor, so the original content is not modified. This way you can create multiple projections from your content without reloading the file or reverting the changes made by the filter command. Search for commands with `into a new editor` at the end to use this feature.
- Protip:* There are commands to copy or cut resulting lines to the clipboard.
- Protip:* These commands search/match in a case insensitive manner. To use case sensitive search/match, set the value of the `textPowerTools.caseSensitiveFiltering` setting to `true`.

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `textPowerTools.filterLinesIncludingString` | %command.filterLinesIncludingString.title% | Text Power Tools |
| `textPowerTools.filterLinesIncludingStringToNewEditor` | %command.filterLinesIncludingStringToNewEditor.title% | Text Power Tools |
| `textPowerTools.copyLinesIncludingStringToClipboard` | %command.copyLinesIncludingStringToClipboard.title% | Text Power Tools |
| `textPowerTools.cutLinesIncludingStringToClipboard` | %command.cutLinesIncludingStringToClipboard.title% | Text Power Tools |
| `textPowerTools.clearFilterTextStringHistory` | %command.clearFilterTextStringHistory.title% | Text Power Tools |
| `textPowerTools.filterLinesMatchingRegex` | %command.filterLinesMatchingRegex.title% | Text Power Tools |
| `textPowerTools.filterLinesMatchingRegexToNewEditor` | %command.filterLinesMatchingRegexToNewEditor.title% | Text Power Tools |
| `textPowerTools.copyLinesMatchingRegexToClipboard` | %command.copyLinesMatchingRegexToClipboard.title% | Text Power Tools |

*(Plus 261 additional extension commands accessible via Command Palette)*

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `textPowerTools.caseSensitiveFiltering` | `boolean` | %properties |
| `textPowerTools.defaultPadString` | `string` | %properties |
| `textPowerTools.insertUppercaseHexNumbers` | `boolean` | %properties |
| `textPowerTools.insertUppercaseGuids` | `boolean` | %properties |
| `textPowerTools.defaultGuidType` | `string` | %properties |
| `textPowerTools.loremIpsum.wordsPerSentence.min` | `number` | %properties |

*(Supports 10 total configurable settings in `.vscode/settings.json`)*

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob search <term>
```

### 💡 Mobile Execution Details
- **Headless Action**: Performs fast case-insensitive keyword searches across all .py, .json, .tsv, and .md files.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob search 'vignette'
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when searching for asset names, functions, or configuration values.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
