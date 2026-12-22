---
description: View, remember, or forget entries in .claude/kb.json.
---

# Knowledge Base Manager

Manage persistent project memory stored in `.claude/kb.json`: $ARGUMENTS

## Usage

- **List all**: `python3 .claude/scripts/kb-manager.py list`
- **Search**: `python3 .claude/scripts/kb-manager.py list "<keyword>"`
- **Remember**: `python3 .claude/scripts/kb-manager.py add "<fact>" --key "<topic>" --tags "<tag1,tag2>"`
- **Forget**: `python3 .claude/scripts/kb-manager.py forget "<id or keyword>"`

*(On Windows without `python3`, use `python` instead.)*

## Rules

- Confirm what was added or removed with its entry ID (`kb-XXX`).
- Keep entries concise, factual, and free of secrets or credentials.
