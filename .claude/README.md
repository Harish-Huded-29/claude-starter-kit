# .claude Directory Guide

Shared configuration directory read automatically by **Claude Code** (and usable by **Antigravity** via `CLAUDE.md`).

```text
.claude/
├── agents/                      # Specialized subagents
│   ├── researcher.md            # Read-only exploration (model: haiku, graphify-first)
│   ├── git-ops.md               # Git status/diff/commit/push (model: haiku)
│   ├── code-reviewer.md         # Review (inherits user's selected model)
│   ├── code-simplifier.md       # Ponytail-aligned simplification (inherits user's model)
│   └── test-writer.md           # Test generation (inherits user's model)
├── commands/                    # Slash commands (/<name>)
│   ├── onboard.md               # /onboard — graphify-first orientation (low effort)
│   ├── status.md                # /status — git + kb + graph state (low effort)
│   ├── pr-summary.md            # /pr-summary — PR description from diff (low effort)
│   ├── push.md                  # /push — safe review, commit & push (low effort)
│   └── kb.md                    # /kb — list/add/forget entries in kb.json
├── hooks/                       # Automatic lifecycle hooks
│   ├── session-init.sh          # SessionStart: initializes kb.json & checks graphify
│   ├── validate-bash.sh         # PreToolUse(Bash): blocks destructive commands
│   └── auto-format.sh           # PostToolUse(Edit|Write): formats edited files
├── rules/                       # Reference docs (NOT auto-loaded; read on demand)
│   ├── code-style.md
│   ├── effort-routing.md
│   ├── git.md
│   ├── graphify-and-ponytail.md
│   ├── security.md
│   └── testing.md
├── scripts/                     # Deterministic helper scripts
│   └── kb-manager.py            # CLI for .claude/kb.json (init/add/forget/list)
├── skills/                      # Reusable task skills (SKILL.md)
│   ├── code-review/SKILL.md
│   ├── explain-code/SKILL.md
│   ├── generate-tests/SKILL.md
│   ├── refactor-code/SKILL.md
│   └── review-mr/SKILL.md
├── kb.json                      # Persistent project memory ("remember" / "forget")
├── settings.json                # Team-shared permissions & hooks
└── settings.local.json.example  # Copy to settings.local.json (gitignored)
```

See the root [README.md](../README.md) for full usage instructions, what to put where, and how automatic first-chat initialization works.
