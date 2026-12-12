---
name: cloudflare-security-audit
description: Cloudflare 6-Phase Codebase Security Audit & Adversarial Bug Disprove Engine. Audits entire repositories across 6 phases and uses fresh adversarial verifier logic to disprove false positives before reporting.
version: 1.0.0
type: native_skill
author: Cloudflare & Satyanarayan Mobile Studio
created_at: 2026-11-14T09:40:00+05:30
---

# 🛡️ Cloudflare 6-Phase Codebase Security Audit Engine

> 📱 **Universal Operating Environment**: Android Phone (Termux CLI) & Desktop (Antigravity IDE / VS Code / Terminal).  
> 🎬 **Executive Persona**: Senior Security Engineer & Satyanarayan Mobile Studio Director.  
> ⚡ **Framework**: Official Cloudflare `security-audit-skill` (`https://github.com/cloudflare/security-audit-skill`).  
> 🚀 **CLI Command**: `python studio.py mob security [target_directory]`

---

## 🌟 Overview & Core Philosophy

Traditional static application security testing (SAST) tools generate hundreds of annoying false positives that fatigue developers. **Cloudflare's `security-audit-skill`** fundamentally changes this by implementing a **6-Phase Adversarial Verification Protocol**:
Every candidate vulnerability discovered during hunting is aggressively challenged by an independent verifier logic designed specifically to **disprove the bug** before it ever enters your report.

```text
+-------------------------------------------------------------------------------+
|                    CLOUDFLARE 6-PHASE SECURITY AUDIT ENGINE                   |
+-------------------------------------------------------------------------------+
  [Phase 1] Reconnaissance & Attack Surface Mapping (Entry points, routes, trust)
     │
     ▼
  [Phase 2] Coverage-Led Vulnerability Hunting (Secrets, SQLi, RCE, Deser, CORS)
     │
     ▼
  [Phase 3] ⚔️ Adversarial Disprove Engine (Tests mocks, templates, comments, static args)
     │
     ▼
  [Phase 4] Schema-Validated Structured Output (FINDINGS.json)
     │
     ▼
  [Phase 5] Coverage Ledger & State Ledger (coverage-ledger.json)
     │
     ▼
  [Phase 6] Executive Markdown & Terminal Report (REPORT.md)
```

---

## 🛠️ How to Run in Satyanarayan Studio

### 📱 Android Termux CLI & Desktop
```bash
# 1. Audit the current repository root:
python studio.py mob security

# 2. Audit a specific project or subfolder:
python studio.py mob security "📁 🎬 Projects/🎬 My_Project"

# 3. Alias:
python studio.py mob audit
```

---

## 📋 The 6 Audit Phases Explained

1. **Phase 1: Reconnaissance (Architecture & Boundary Mapping)**:
   - Identifies all primary entry points (`studio.py`, `app.py`, `server.py`, `main.py`, `index.js`).
   - Maps sensitive configuration files (`.env`, private keys, certificates, secrets).
   - Establishes external trust boundaries and unauthenticated inputs.

2. **Phase 2: Invariant & Vulnerability Hunting**:
   - **Hardcoded Secrets (CWE-798)**: OpenAI, Anthropic, Cartesia, AWS, GitHub tokens, JWTs, DB URIs.
   - **Remote Code Execution (CWE-78 / CWE-95)**: `eval()`, `exec()`, `os.system()`, `shell=True`.
   - **Insecure Deserialization (CWE-502)**: Python `pickle.loads()`, unsafe `yaml.load()`.
   - **Injection Flaws (CWE-89 / CWE-77)**: String formatted SQL queries, dynamic shell command templates.
   - **Permissive Configurations (CWE-942)**: Wildcard CORS (`Access-Control-Allow-Origin: *`), debug modes.

3. **Phase 3: Adversarial Validation (The Cloudflare Disprove Filter)**:
   - Any candidate residing in test harnesses (`tests/`, `mock/`, `fixture/`) is **disproven and rejected**.
   - Any candidate matching placeholder strings (`your-api-key`, `dummy`, `example`, `...`) is **disproven and rejected**.
   - Any candidate inside code comments is **disproven and rejected**.
   - Any subprocess call using static lists with zero variable interpolation is **disproven and rejected**.
   - **Only verified, viable security risks survive into the final report!**

4. **Phase 4 & 5: Structured Machine-Readable Ledgers**:
   - Outputs schema-validated `FINDINGS.json` categorized by `CONFIRMED`, `NEEDS_VALIDATION`, and `REJECTED`.
   - Outputs `coverage-ledger.json` proving exact files examined and execution status.

5. **Phase 6: Executive Target-Neutral Reporting**:
   - Writes clean, comprehensive `REPORT.md` with executive metrics, confirmed vulnerability remediation steps, and false-positive reduction statistics.
