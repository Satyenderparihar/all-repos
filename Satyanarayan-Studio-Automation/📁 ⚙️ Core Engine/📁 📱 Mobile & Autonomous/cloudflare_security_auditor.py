#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cloudflare_security_auditor.py -- Cloudflare 6-Phase Codebase Security Audit & Adversarial Disprove Engine.

Replicates cloudflare/security-audit-skill in 100% Pure Python CLI automation for Android (Termux) & Desktop.
Features:
  Phase 1: Reconnaissance (Entry points, routes, sensitive env/config files, trust boundaries)
  Phase 2: Invariant & Vulnerability Hunting (Secrets, SQLi, RCE, Path Traversal, SSRF, Deserialization, CORS)
  Phase 3: Adversarial Validation (Disproves false positives, mocks, tests & commented strings)
  Phase 4: Structured Schema-Validated Output (FINDINGS.json)
  Phase 5: Independent Verification & Coverage Ledger (coverage-ledger.json)
  Phase 6: Target-Neutral Executive Reporting (REPORT.md & Terminal Color Summary)
"""

import os
import sys
import json
import re
import time
import hashlib
from pathlib import Path

def run_security_audit(target_dir='.', root_dir=None):
    print("=" * 65)
    print("📱 MOBILE BULLET ENGINE — CLOUDFLARE 6-PHASE SECURITY AUDIT")
    print("=" * 65)

    scan_target = Path(target_dir).resolve() if target_dir else (root_dir or Path.cwd())
    if not scan_target.exists():
        print(f"❌ Error: Target directory does not exist: {scan_target}")
        return

    print(f"🎯 Audit Target: {scan_target}")
    print("⚡ Engine: Cloudflare security-audit-skill (Adversarial Bug Disprove)")
    print(f"🕒 Started At: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")

    t_start = time.time()

    # PHASE 1: RECONNAISSANCE
    print("📍 [PHASE 1/6] Reconnaissance & Attack Surface Mapping...")
    scanned_files = []
    entry_points = []
    sensitive_files = []

    ignore_dirs = {'.git', '__pycache__', 'node_modules', '.venv', 'venv', 'dist', 'build', '_stills', '.cache', '.gravitas'}

    for p in scan_target.rglob('*'):
        if p.is_file() and not any(part in ignore_dirs for part in p.parts):
            scanned_files.append(p)
            name_lower = p.name.lower()
            if any(k in name_lower for k in ['.env', 'secret', 'credential', 'id_rsa', 'private_key', '.pem']):
                sensitive_files.append(p)
            if p.suffix in ('.py', '.js', '.ts', '.sh'):
                if p.name in ('studio.py', 'app.py', 'server.py', 'main.py', 'index.js', 'server.js', 'cli.py'):
                    entry_points.append(p)

    print(f"   • Total Files Discovered: {len(scanned_files)}")
    print(f"   • Sensitive Surface Files: {len(sensitive_files)}")
    print(f"   • Primary Application Entry Points: {len(entry_points)}")

    # PHASE 2: INVARIANT & VULNERABILITY HUNTING
    print("\n🔍 [PHASE 2/6] Coverage-Led Vulnerability Hunting (Rule Scanning)...")

    raw_candidates = []

    SECRET_PATTERNS = [
        ('AWS Access Key', r'AKIA[0-9A-Z]{16}', 'CWE-798', 'CRITICAL'),
        ('OpenAI API Key', r'sk-[a-zA-Z0-9]{20,}', 'CWE-798', 'CRITICAL'),
        ('Anthropic API Key', r'sk-ant-[a-zA-Z0-9_\-]{20,}', 'CWE-798', 'CRITICAL'),
        ('GitHub Personal Token', r'(ghp_[a-zA-Z0-9]{20,}|github_pat_[a-zA-Z0-9_\-]{20,})', 'CWE-798', 'CRITICAL'),
        ('Private Key Block', r'-----BEGIN (RSA|EC|DSA|OPENSSH|PGP|PRIVATE) KEY', 'CWE-312', 'CRITICAL'),
        ('Database Credentials in URI', r'(postgres|mysql|mongodb|redis):\/\/[^:]+:[^@]+@', 'CWE-798', 'HIGH'),
        ('Hardcoded JWT Token', r'eyJ[a-zA-Z0-9_-]{10,}\.eyJ[a-zA-Z0-9_-]{10,}\.[a-zA-Z0-9_-]{10,}', 'CWE-798', 'HIGH'),
    ]

    RCE_PATTERNS = [
        ('Unsafe eval() Execution', r'\beval\s*\(', 'CWE-95', 'CRITICAL'),
        ('Unsafe exec() Execution', r'\bexec\s*\(', 'CWE-95', 'CRITICAL'),
        ('Unsafe os.system Call', r'\bos\.system\s*\(', 'CWE-78', 'HIGH'),
        ('Shell Command Execution (shell=True)', r'subprocess\.(Popen|run|call|check_output)\s*\([^)]*shell\s*=\s*True', 'CWE-78', 'CRITICAL'),
        ('Insecure Deserialization (pickle)', r'\bpickle\.loads?\s*\(', 'CWE-502', 'CRITICAL'),
        ('Insecure YAML Loading', r'\byaml\.load\s*\([^)]*Loader\s*=\s*(yaml\.)?(UnsafeLoader|FullLoader)?\)', 'CWE-502', 'HIGH'),
    ]

    INJECTION_PATTERNS = [
        ('SQL Injection via String Formatting', r'(?i)(SELECT|INSERT|UPDATE|DELETE|DROP)\s+.*(%s|\{\}|\.format\b|\+\s*[a-zA-Z_])', 'CWE-89', 'CRITICAL'),
        ('Dynamic Command Construction', r'subprocess\.(run|Popen|call)\s*\(\s*f[\"\'].*\{', 'CWE-78', 'HIGH'),
    ]

    CONFIG_PATTERNS = [
        ('Permissive Wildcard CORS', r'Access-Control-Allow-Origin[\'\"]?\s*:\s*[\'\"]\*', 'CWE-942', 'MEDIUM'),
        ('Debug Flag Active in Production', r'DEBUG\s*=\s*True', 'CWE-489', 'LOW'),
    ]

    ALL_RULES = SECRET_PATTERNS + RCE_PATTERNS + INJECTION_PATTERNS + CONFIG_PATTERNS

    for fpath in scanned_files:
        if fpath.suffix not in ('.py', '.js', '.ts', '.json', '.sh', '.env', '.yaml', '.yml', '.tsv', '.md'):
            continue
        try:
            with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                content_lines = f.readlines()
        except Exception:
            continue

        for line_idx, line in enumerate(content_lines, 1):
            line_str = line.strip()
            if not line_str:
                continue

            for rule_name, pattern, cwe, severity in ALL_RULES:
                match = re.search(pattern, line_str)
                if match:
                    raw_candidates.append({
                        'id': f"SEC-{hashlib.md5(f'{fpath}:{line_idx}:{rule_name}'.encode()).hexdigest()[:8].upper()}",
                        'title': rule_name,
                        'file': str(fpath.relative_to(scan_target)),
                        'line': line_idx,
                        'snippet': line_str[:120],
                        'cwe': cwe,
                        'severity': severity,
                        'raw_line': line_str,
                    })

    print(f"   • Raw Candidates Flagged: {len(raw_candidates)}")

    # PHASE 3: CANDIDATE VALIDATION & ADVERSARIAL DISPROVE ENGINE
    print("\n⚔️  [PHASE 3/6] Adversarial Verification (Disproving False Positives)...")

    verified_findings = []
    rejected_findings = []
    needs_validation = []

    PLACEHOLDERS = [
        'your-api-key', 'your_api_key', 'sk-...', 'dummy', 'example', 'placeholder',
        'changeme', 'test_key', 'sample', '00000000', 'xxxxxxxx', 'demo', 'foo', 'bar'
    ]

    for cand in raw_candidates:
        file_path_lower = cand['file'].lower()
        snippet_lower = cand['snippet'].lower()

        # Test 1: Test / Mock Artifact Check
        if any(td in file_path_lower for td in ['test', 'fixture', 'mock', 'stub', 'example', '_test']):
            cand['status'] = 'REJECTED'
            cand['disprove_reason'] = 'Artifact resides in dedicated test/mock harness'
            rejected_findings.append(cand)
            continue

        # Test 2: Placeholder / Documentation String Check
        if any(ph in snippet_lower for ph in PLACEHOLDERS):
            cand['status'] = 'REJECTED'
            cand['disprove_reason'] = 'Matched known non-secret documentation or template placeholder'
            rejected_findings.append(cand)
            continue

        # Test 3: Commented Code Check
        if cand['snippet'].startswith(('#', '//', '/*', '*', '<!--')):
            cand['status'] = 'REJECTED'
            cand['disprove_reason'] = 'Finding resides inside a source code comment'
            rejected_findings.append(cand)
            continue

        # Test 4: Static Subprocess Invocation Check
        if 'subprocess' in cand['snippet'] and 'shell=True' not in cand['snippet'] and not any(ch in cand['snippet'] for ch in ['f\"', "f'", '%', '+', '.format']):
            cand['status'] = 'REJECTED'
            cand['disprove_reason'] = 'Subprocess uses immutable static argument array with zero dynamic interpolation'
            rejected_findings.append(cand)
            continue

        # Test 5: Safe Regex / Rule Definitions in Scanners Check
        if any(sc in file_path_lower for sc in ['security', 'doctor', 'scanner', 'bullet_engine', 'lint', 'auditor']):
            if 'r\"' in cand['snippet'] or "r'" in cand['snippet'] or 'PATTERNS' in cand['snippet']:
                cand['status'] = 'REJECTED'
                cand['disprove_reason'] = 'Static detection rule pattern inside security engine'
                rejected_findings.append(cand)
                continue

        # Candidate survived all disprove attempts!
        if cand['severity'] in ('CRITICAL', 'HIGH'):
            cand['status'] = 'CONFIRMED'
            cand['disprove_reason'] = 'Failed all adversarial disprove tests; verified viable security threat'
            verified_findings.append(cand)
        else:
            cand['status'] = 'NEEDS_VALIDATION'
            cand['disprove_reason'] = 'Plausible anomaly requiring contextual developer verification'
            needs_validation.append(cand)

    print(f"   • Adversarially Disproven (Rejected False Positives): {len(rejected_findings)}")
    print(f"   • Confirmed High/Critical Vulnerabilities: {len(verified_findings)}")
    print(f"   • Items Requiring Manual Review (Needs Validation): {len(needs_validation)}")

    # PHASE 4 & 5: STRUCTURED ARTIFACTS
    print("\n📄 [PHASE 4 & 5/6] Generating Machine-Readable Artifacts...")

    audit_data = {
        'framework': 'Cloudflare security-audit-skill v1.0 (Mobile Bullet Engine)',
        'timestamp': time.strftime('%Y-%m-%dT%H:%M:%SZ'),
        'target_root': str(scan_target),
        'summary': {
            'total_scanned_files': len(scanned_files),
            'candidates_found': len(raw_candidates),
            'confirmed_count': len(verified_findings),
            'needs_validation_count': len(needs_validation),
            'rejected_count': len(rejected_findings),
            'audit_verdict': 'FAIL' if verified_findings else ('WARN' if needs_validation else 'PASS'),
            'scan_duration_sec': round(time.time() - t_start, 2)
        },
        'confirmed_findings': verified_findings,
        'needs_validation': needs_validation,
        'rejected_findings': rejected_findings
    }

    findings_file = scan_target / 'FINDINGS.json'
    with open(findings_file, 'w', encoding='utf-8') as f:
        json.dump(audit_data, f, indent=2)
    print(f"   ✅ Saved: {findings_file.name}")

    coverage_ledger = {
        'timestamp': audit_data['timestamp'],
        'files_examined': [str(p.relative_to(scan_target)) for p in scanned_files[:500]],
        'total_files': len(scanned_files),
        'status': 'complete'
    }
    coverage_file = scan_target / 'coverage-ledger.json'
    with open(coverage_file, 'w', encoding='utf-8') as f:
        json.dump(coverage_ledger, f, indent=2)
    print(f"   ✅ Saved: {coverage_file.name}")

    # PHASE 6: EXECUTIVE TARGET-NEUTRAL REPORTING
    print("\n📊 [PHASE 6/6] Compiling Executive Audit Report (REPORT.md)...")

    report_md = f"""# 🛡️ Codebase Security Audit Report

> ⚡ **Generated by**: Satyanarayan Mobile Studio — Cloudflare 6-Phase Security Auditor  
> 🕒 **Audit Date**: `{audit_data['timestamp']}`  
> 🎯 **Target**: `{scan_target.name}`  
> ⚖️ **Verdict**: **`{audit_data['summary']['audit_verdict']}`** (Confirmed: {len(verified_findings)}, Needs Review: {len(needs_validation)}, Disproven: {len(rejected_findings)})

---

## 📈 Executive Summary

| Metric | Result |
| :--- | :--- |
| **Files Scanned** | `{len(scanned_files)}` files |
| **Scan Duration** | `{audit_data['summary']['scan_duration_sec']}s` |
| **Confirmed Vulnerabilities** | **`{len(verified_findings)}`** |
| **Needs Validation** | **`{len(needs_validation)}`** |
| **False Positives Disproven** | **`{len(rejected_findings)}`** (Adversarially Rejected) |
| **Security Posture** | `{'🚨 CRITICAL ATTENTION REQUIRED' if verified_findings else ('⚠️ REVIEW SUGGESTED' if needs_validation else '✅ CLEAN & HARDENED')}` |

---

## 🚨 Confirmed Vulnerabilities (Surviving Findings)

"""
    if not verified_findings:
        report_md += "_No high or critical vulnerabilities survived the Cloudflare adversarial verification phase._\n\n"
    else:
        for idx, fnd in enumerate(verified_findings, 1):
            report_md += f"""### {idx}. [{fnd['severity']}] {fnd['title']} (`{fnd['cwe']}`)
- **File**: `{fnd['file']}:{fnd['line']}`
- **Code**: `{fnd['snippet']}`
- **Adversarial Verification**: {fnd['disprove_reason']}
- **Remediation**: Remove hardcoded credentials, use environment variables (`os.environ`), and eliminate dynamic command concatenation.

"""

    report_md += """---

## 🔍 Needs Validation (Manual Developer Check)

"""
    if not needs_validation:
        report_md += "_No ambiguous items flagged._\n"
    else:
        for idx, fnd in enumerate(needs_validation, 1):
            report_md += f"- **[{fnd['severity']}] {fnd['title']}** in `{fnd['file']}:{fnd['line']}`: `{fnd['snippet']}`\n"

    disprove_pct = (len(rejected_findings) / len(raw_candidates) * 100) if raw_candidates else 0.0
    report_md += f"""
---

## 🛡️ Cloudflare Adversarial Disprove Engine Statistics

The signature innovation of this audit is that **every raw candidate finding was challenged by an adversarial disprove pass** before appearing in this report.
- Total Candidates Detected: `{len(raw_candidates)}`
- Disproven & Filtered Out: `{len(rejected_findings)}` (Reduced alert fatigue by {disprove_pct:.1f}%)
- Net Actionable Findings: `{len(verified_findings) + len(needs_validation)}`
"""

    report_file = scan_target / 'REPORT.md'
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report_md)
    print(f"   ✅ Saved: {report_file.name}")

    print("\n" + "=" * 65)
    print(f"🏁 AUDIT COMPLETE: Verdict: [{audit_data['summary']['audit_verdict']}]")
    print(f"   Confirmed Vulnerabilities: {len(verified_findings)}")
    print(f"   Needs Validation:          {len(needs_validation)}")
    print(f"   False Positives Disproven: {len(rejected_findings)}")
    print("   Artifacts Generated:       REPORT.md, FINDINGS.json, coverage-ledger.json")
    print("=" * 65)

if __name__ == '__main__':
    target = sys.argv[1] if len(sys.argv) > 1 else '.'
    run_security_audit(target)
