# Project Memory & Agent Configuration

This repository uses a lean, production-grade `.claude/` setup shared by **Claude Code** and **Antigravity**.

## 1. Automatic First-Chat Initialization

On the start of every session, `.claude/hooks/session-init.sh` runs automatically via `SessionStart`.
In the **first chat** of any new project, before doing broad work:
1. Ensure `.claude/kb.json` exists and read it for stored project facts and preferences.
2. Check if `graphify-out/graph.json` exists:
   - If **missing** and `graphify` is installed, run `graphify .` (or `/graphify .`) automatically.
   - If **missing** and `graphify` is not installed, mention once: `pip install graphifyy` (optional).
3. If `.claude/kb.json` has an empty `project.stack`, detect the stack from root files (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.) and update `project.name` and `project.stack` in `.claude/kb.json`.

## 2. Persistent Knowledge Base (`.claude/kb.json`)

- **When the user says "remember ..."** (or asks to save a rule, decision, or preference):
  Run `python3 .claude/scripts/kb-manager.py add "<fact>" --key "<topic>" --tags "<tags>"` (use `python` on Windows if `python3` is unavailable). Confirm the saved entry ID.
- **When the user says "forget ..."** (or asks to delete a remembered item):
  Run `python3 .claude/scripts/kb-manager.py forget "<id or keyword>"`. Confirm what was deleted.
- Never store secrets, API keys, tokens, or `.env` values in `.claude/kb.json`.

## 3. Graphify-First Traversal (Token Efficiency)

- **Always check `graphify-out/graph.json` before broad `Grep`/`Glob`/file sweeps.**
- Prefer:
  - `graphify query "<question>" --budget 1500`
  - `graphify path "<A>" "<B>"`
  - `graphify explain "<node>"`
- Run `graphify update` after structural code changes so the graph stays accurate.
- Read full source files only for the specific symbols/files identified by the graph.

## 4. Ponytail Discipline (Minimal Code, Zero Bloat)

- Reuse existing helpers, standard library, and native platform features before writing custom code.
- Make the smallest, cleanest change that solves the task.
- Do not add speculative abstractions, dead code, unnecessary dependencies, or filler comments.
- Keep responses concise, factual, and free of fluff.

## 5. Effort & Model Routing

- **Low effort (`haiku`)** for reading, searching, exploring, git status/diff/log, PR summaries, and GitHub pushes:
  - Delegate exploration to `researcher` agent.
  - Delegate git/commit/push ops to `git-ops` agent (`/push`, `/status`, `/pr-summary`).
- **User-selected model only** for thinking, planning, coding, reviewing, simplifying, and testing:
  - Do NOT override the user's model on `code-reviewer`, `code-simplifier`, or `test-writer`.

## 6. Security & Git Hygiene

- **Secrets strictly via env (on the first go)**: never hardcode API keys/tokens/secrets in code. Always read from `.env` locally (or `.dev.vars` for Cloudflare) and from the hosting provider's environment variables/secrets in production (e.g., Cloudflare `env` bindings, `process.env`). Keep `.env.example` updated with placeholder names only; never expose private keys to client bundles.
- **Common-sense security on first write**: validate inputs, use parameterized queries, enforce server-side auth/authz, prevent XSS/CSRF/SSRF/path traversal, restrict CORS, use secure cookie/headers, and never leak stack traces or secrets in logs/errors. Full checklist: `.claude/rules/security.md`.
- Never read, print, commit, or store `.env`, `.env.*`, keys, or credentials (`.claude/settings.json` denies them).
- Before committing or pushing:
  1. Show the exact files being changed.
  2. Briefly summarize the changes.
  3. Ask for confirmation before running `git commit` or `git push`.

## 7. Quick Reference

- **Commands**: `/onboard`, `/status`, `/pr-summary`, `/push`, `/kb`
- **Agents**: `researcher` (low), `git-ops` (low), `code-reviewer`, `code-simplifier`, `test-writer`
- **Skills**: `code-review`, `explain-code`, `generate-tests`, `refactor-code`, `review-mr`
- **Rules** (read on demand, not auto-loaded): `.claude/rules/`
