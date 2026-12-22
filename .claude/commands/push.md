---
description: Safely review, commit, and push changes to GitHub using low effort.
---

# Push to GitHub

Use the **`git-ops`** agent (low effort / `haiku`) for this workflow: $ARGUMENTS

## Steps

1. Check `git status --short`, `git branch --show-current`, and `git diff --stat`.
2. Ensure no secrets (`.env`, `.env.*`, keys, credentials, `settings.local.json`) are staged.
3. Show the user the exact files to commit, a 1-2 line summary, and the proposed commit message.
4. Ask for confirmation before running `git commit` or `git push`.
5. Never force-push unless explicitly requested.
