---
name: deep-research-skill
description: "Multi-stage research architecture with query decomposition, primary-source triangulation, contradiction resolution, and verified citation ledgers."
---

# Deep Research Skill (`#31`)

Rigorous multi-phase investigation workflow for complex technical, market, historical, or scientific topics requiring zero hallucinated facts.

## When to Activate
- Questions requiring multi-source synthesis, primary documentation verification, market sizing, or fact-checked documentary research.
- Anytime shallow first-page summaries are insufficient.

## 4-Stage Investigation Pipeline
1. **Scope & Query Decomposition**:
   - Break the user's question into 4–7 non-overlapping sub-questions: definitions, primary mechanisms, quantitative baselines, counter-evidence, and edge cases.
2. **Primary-First Evidence Gathering**:
   - Prioritize primary sources (official docs, academic papers, filings, GitHub code/issues, API specs) over secondary blog roundups (`search_web` / `agent-reach` / `dev-browser`).
3. **Triangulation & Contradiction Check**:
   - Cross-check any critical metric, date, or causal claim across >=2 independent sources.
   - Explicitly flag conflicting figures, publication dates, methodology limits, or stale data.
4. **Synthesis Report**:
   - Executive Answer (direct, falsifiable, dated).
   - Detailed Evidence Sections with inline source attributions.
   - Confidence Map (`Verified` / `Mixed Evidence` / `Unconfirmed Gap`).

*(Can pair with `evidence-dialogue`, `academic-research-skill`, and `last30days-skill`.)*
