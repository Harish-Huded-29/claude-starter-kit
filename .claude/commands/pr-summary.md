---
description: Generate a pull request description from current changes (low effort).
---

# PR Summary Generator

Use the **`git-ops`** agent (low effort / `haiku`) to generate a PR description: $ARGUMENTS

1. Run `git branch --show-current`, `git log main..HEAD --oneline`, and `git diff main...HEAD --stat`.
2. Summarize the diff (focus on the "why", not raw patch dumps).
3. Output sections: **Summary**, **Changes**, **Testing**, **Notes**.
