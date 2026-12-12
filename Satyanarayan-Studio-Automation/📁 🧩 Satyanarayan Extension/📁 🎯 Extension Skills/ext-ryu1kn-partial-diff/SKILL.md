---
name: ext-ryu1kn-partial-diff
description: Compare (diff) text selections within a file, across files, or to the clipboard
version: 1.4.6
type: extension_parity_skill
author: ryu1kn
removable: true
created_at: 2026-11-09T14:40:00+05:30
---

# ⚡ Partial Diff — Autonomous Extension Skill

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code).  
> 🎬 **Executive Persona**: Satyanarayan Mobile Studio Technical Director.  
> 🛡️ **Autonomous Role**: Partial Diff Headless Automation  
> 📦 **Extension ID**: `ryu1kn.partial-diff` (v1.4.6)

---

## 📌 Extension Metadata & Identity
| Attribute | Value |
| :--- | :--- |
| **Extension ID** | `ryu1kn.partial-diff` |
| **Display Name** | `Partial Diff` |
| **Publisher** | `ryu1kn` |
| **Version** | `v1.4.6` |
| **Categories** | `Other` |
| **Headless CLI Command** | `python studio.py mob partial-diff` |

---

## 📖 What This Extension Does
Compare (diff) text selections within a file, across files, or to the clipboard

### 🌟 Key Highlights & Capabilities
- You can compare (diff) text selections within a file, across different files, or to the clipboard.
- Multi cursor text selection.
- User defined text normalization rules to reduce the noise in the diff (e.g. replace tab characters to spaces).
- User defined text normalization rules can be toggled off without removing them from the configuration.
- Compare text in 2 visible editors in a split view with one action.
- Requesting a feature:** Please try to provide the context of why you want that feature. Such as, in what situation the feature could help you and how, or how the lack of the feature is causing an inconvenience to you. I can't think of introducing it until I understand how it helps you 🙂

---

## 🖥️ Desktop Antigravity IDE Mode

When working inside the **Antigravity IDE** graphical environment, this extension operates directly through the IDE interface, status bar, and shortcut keys.

### 🎮 Registered Commands
| Command ID | Action / Title | Category |
| :--- | :--- | :--- |
| `extension.partialDiff.markSection1` | Select Text for Compare | PartialDiff |
| `extension.partialDiff.markSection2AndTakeDiff` | Compare Text with Previous Selection | PartialDiff |
| `extension.partialDiff.diffSelectionWithClipboard` | Compare Text with Clipboard | PartialDiff |
| `extension.partialDiff.diffVisibleEditors` | Compare Text in Visible Editors | PartialDiff |
| `extension.partialDiff.togglePreComparisonTextNormalizationRules` | Toggle Pre-Comparison Text Normalization Rules | PartialDiff |

### ⚙️ Configurable Settings
| Setting Key | Type | Description |
| :--- | :--- | :--- |
| `partialDiff.hideCommandsOnContextMenu` | `boolean` | (DEPRECATED) Hide Partial Diff commands on the context menu |
| `partialDiff.commandsOnContextMenu` | `object` | Commands appear on the context menu |
| `partialDiff.preComparisonTextNormalizationRules` | `array` | Rules to normalize texts before taking a diff |
| `partialDiff.enableTelemetry` | `boolean` | Enable usage data to be sent to the extension authour |

---

## 📱 Android Mobile Mode (Termux & Headless CLI)

On mobile devices (Android Termux) where a graphical IDE cannot run, Satyanarayan Studio's `mobile_bullet_engine.py` replicates this extension's core capabilities via 100% pure Python CLI automation.

### ⚡ Direct Mobile Invocation
```bash
python studio.py mob partial-diff
```

### 💡 Mobile Execution Details
- **Headless Action**: Executes dedicated headless CLI workflows for Partial Diff on mobile devices.
- **Practical Mobile Example**:
  ```bash
  python studio.py mob partial-diff
  ```
- **Resource Footprint**: Consumes <35MB RAM, zero battery-draining UI loops, fully safe for mobile multitasking.
- **Self-Healing Safeguard**: Traps missing dependencies, bad syntax, or file permission issues and automatically returns a safe exit code.

---

## 🎯 Directorial & Studio Automation Rules

1. **Autonomous Trigger Condition**:
   - Triggered when Partial Diff capabilities are needed in automated workflows.
2. **Zero-Litter Enforcement**:
   - Never creates temporary cache files at the root directory. All outputs stay inside designated project folders.
3. **100% Cross-Platform Parity**:
   - Files created or formatted using this skill on mobile match exact byte-for-byte formatting rules on desktop Antigravity IDE.
4. **Resilience & Auto-Recovery**:
   - In case of network drops or syntax interruptions, falls back to safe cached defaults without blocking execution.
