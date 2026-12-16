---
name: retention-heatmap-auditor
description: Audience Retention Heatmap & Drop-Off Auditor for Satyanarayan Studio. Pre-scans scripts and edit timelines to predict viewer drop-off points, detect visual holds (>2.2s), and prescribe micro-pacing fixes to guarantee 70%+ retention.
license: MIT
---

# Retention Heatmap Auditor

The pre-render audience retention scanner for Satyanarayan Studio. Catches boring moments and viewer fatigue before the video is published.

## 🛠️ CLI Usage

```bash
# Scan project's LINES.tsv for drop-off risks
python3 ~/.gemini/config/skills/retention-heatmap-auditor/scripts/retention_auditor.py --lines LINES.tsv
```
