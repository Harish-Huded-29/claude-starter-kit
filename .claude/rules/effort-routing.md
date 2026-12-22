# Effort & Model Routing

This setup splits work cleanly between **low effort** (fast, cheap) and **user-selected model** (full quality):

| Task Type | Model / Effort | Where Configured |
| --- | --- | --- |
| Reading, exploring, searching codebase | Low effort (`haiku`) | `.claude/agents/researcher.md` |
| Git status, diffs, commits, PR summary, push | Low effort (`haiku`) | `.claude/agents/git-ops.md`, `/status`, `/push`, `/pr-summary` |
| Quick onboarding & KB lookups | Low effort (`haiku`) | `/onboard`, `/kb` |
| Coding, editing, debugging, architecture, thinking | **User's selected model only** | Default session + `code-reviewer`, `code-simplifier`, `test-writer` (no `model:` override) |

## Rule

Never hardcode `model: opus` or `model: sonnet` on coding, review, simplification, or test-writing agents. Omitting `model:` in frontmatter makes Claude Code inherit whatever model the user selected.
