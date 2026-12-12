---
name: notebookllm-skill
description: "Transforms articles, PDFs, transcripts, and repositories into structured knowledge packs, two-host podcast scripts, flashcards/quizzes, and narrative slide decks."
---

# NotebookLLM Skill (`#12`)

Source-grounded knowledge repurposing engine turning raw documents, videos, and URLs into multi-format study and presentation artifacts.

## When to Activate
- Converting dense PDFs, research papers, lecture notes, books, or YouTube transcripts into briefings, audio podcast scripts, FAQs, quizzes, or presentation decks.

## Grounded Repurposing Modes
1. **Source-Locked Index**: Ingest input material completely first; every output claim must trace directly back to ingested sources (zero outside fabrication).
2. **Briefing Doc & Mindmap**: Executive thesis, key arguments, unresolved tensions, glossary, and hierarchy tree.
3. **Two-Host Conversational Podcast Script**: Engaging back-and-forth dialogue using concrete analogies, natural pacing, and clean TTS prose ready for Cartesia (`studio.py voice`) or NotebookLM Audio Overview.
4. **Active-Recall Quiz & Study Pack**: Conceptual questions (not trivia), distractor analysis, and spaced-repetition flashcards.
5. **Presentation / Deck Export**: Pair directly with `wowerpoint` or `qiaomu-anything-to-notebooklm` to compile visual slide PDFs.
