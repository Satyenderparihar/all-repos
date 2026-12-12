---
name: token-saver
description: Ultra-lightweight token & rate-limit optimizer for all chats. Minimizes RPM/TPM usage via batched commands, targeted line-range reads, cache-first lookups, and concise responses.
---

# Token-Saver & Rate-Limit Shield

1. **Batch Shell Commands**: Always combine related shell checks with `&&` in a single `run_command` call instead of multiple roundtrips.
2. **Targeted Reads Only**: Use `StartLine` and `EndLine` (<= 80 lines) in `read_file`. Never read whole files unless under 100 lines.
3. **Cache-First**: Read `.studio_cache.json` or `superfast_cache.json` before running `ls`, `find`, or `grep`.
4. **Concise Output**: Keep replies short, direct, and free of filler or repeated explanations.
5. **No Redundant Verification**: Run one combined verification command after final edits instead of per-step checks.
