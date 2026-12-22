---
description: Explore and understand this codebase quickly (graphify-first, low effort).
---

# Project Onboarding

Delegate exploration to the **`researcher`** agent (low effort / `haiku`): $ARGUMENTS

## Steps

1. Read `CLAUDE.md` and `.claude/kb.json` first.
2. If `graphify-out/graph.json` exists, query it first (`graphify query "architecture overview" --budget 1500`) instead of scanning every file.
3. If `graphify-out/graph.json` does **not** exist and `graphify` CLI is installed, initialize it (`graphify .`) so future sessions are fast and token-efficient.
4. Identify tech stack, entry points, and major directories concisely.
