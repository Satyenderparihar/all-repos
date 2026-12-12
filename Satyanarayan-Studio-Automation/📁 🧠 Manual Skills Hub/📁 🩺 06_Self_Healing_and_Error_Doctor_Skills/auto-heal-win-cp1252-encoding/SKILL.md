---
name: auto-heal-win-cp1252-encoding
description: Autonomous Self-Healing Skill for Win Cp1252 Encoding in Satyanarayan Studio. Automatically resolves Windows default CP-1252 console encoding cannot output Unicode characters (✓, ✗, emojis)..
---

# 🛡️ Win Cp1252 Encoding — Autonomous Self-Healing Skill

## 1. Problem Signature
- **Error ID**: `win_cp1252_encoding`
- **Root Cause**: Windows default CP-1252 console encoding cannot output Unicode characters (✓, ✗, emojis).

## 2. Automated Diagnostic Pattern
```
UnicodeEncodeError: charmap codec cannot encode character
```

## 3. Proven Self-Healing Resolution
- **Resolution Strategy**: Inject UTF-8 stdout/stderr reconfigure at script entry point.
- **Auto-Patch Code**:
```python
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
```

## 4. Inviolable Prevention Rule
Whenever this error pattern is encountered in any script, pipeline step, or chat session:
1. Apply the resolution above autonomously without interrupting the user.
2. Verify resolution with `python studio.py daily`.
3. Preserve clean logs in `memory/error_knowledge_base.json`.
