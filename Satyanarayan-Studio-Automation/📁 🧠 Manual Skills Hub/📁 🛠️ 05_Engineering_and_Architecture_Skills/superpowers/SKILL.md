---
name: superpowers
description: "Makes Claude brainstorm, plan, execute with subagents, apply TDD, debug systematically, and review like a senior engineer. Includes 15 upstream SKILL.md playbooks from github.com/obra/superpowers."
---

# superpowers (`github.com/obra/superpowers`)

> **Upstream Source**: `https://github.com/obra/superpowers`  
> **Installed Sub-Skills**: `15` executable `SKILL.md` modules in [`subskills/`](subskills/)

## When to Activate
- Makes Claude brainstorm, plan, execute with subagents, apply TDD, debug systematically, and review like a senior engineer.
- Before executing a task in this domain, inspect the matching `subskills/<name>/SKILL.md` below and follow its exact steps, rubrics, and checklists verbatim.

## How to Use
1. Identify the user's concrete goal (audit, design, plan, code, copy, pricing, research, render, etc.).
2. Read the most relevant sub-skill `SKILL.md` from the directory table below (`subskills/...`).
3. Apply its instructions directly, citing the loaded sub-skill cleanly. If top-level upstream conventions exist, also check `UPSTREAM_CLAUDE.md` or `UPSTREAM_README.md`.

## Included Sub-Skills (15)

| Sub-Skill | Path | Purpose |
| :--- | :--- | :--- |
| `brainstorming` | [`subskills/brainstorming/SKILL.md`](subskills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning a |
| `diagnosing-superpowers` | [`subskills/diagnosing-superpowers/SKILL.md`](subskills/diagnosing-superpowers/SKILL.md) | Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a |
| `dispatching-parallel-agents` | [`subskills/dispatching-parallel-agents/SKILL.md`](subskills/dispatching-parallel-agents/SKILL.md) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| `executing-plans` | [`subskills/executing-plans/SKILL.md`](subskills/executing-plans/SKILL.md) | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or |
| `finishing-a-development-branch` | [`subskills/finishing-a-development-branch/SKILL.md`](subskills/finishing-a-development-branch/SKILL.md) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| `receiving-code-review` | [`subskills/receiving-code-review/SKILL.md`](subskills/receiving-code-review/SKILL.md) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - |
| `requesting-code-review` | [`subskills/requesting-code-review/SKILL.md`](subskills/requesting-code-review/SKILL.md) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| `subagent-driven-development` | [`subskills/subagent-driven-development/SKILL.md`](subskills/subagent-driven-development/SKILL.md) | Use when executing implementation plans with independent tasks in the current session |
| `systematic-debugging` | [`subskills/systematic-debugging/SKILL.md`](subskills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| `test-driven-development` | [`subskills/test-driven-development/SKILL.md`](subskills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code |
| `using-git-worktrees` | [`subskills/using-git-worktrees/SKILL.md`](subskills/using-git-worktrees/SKILL.md) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated wo |
| `using-superpowers` | [`subskills/using-superpowers/SKILL.md`](subskills/using-superpowers/SKILL.md) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarif |
| `verification-before-completion` | [`subskills/verification-before-completion/SKILL.md`](subskills/verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and  |
| `writing-plans` | [`subskills/writing-plans/SKILL.md`](subskills/writing-plans/SKILL.md) | Use when you have a spec or requirements for a multi-step task, before touching code |
| `writing-skills` | [`subskills/writing-skills/SKILL.md`](subskills/writing-skills/SKILL.md) | Use when creating new skills, editing existing skills, or verifying skills work before deployment |
