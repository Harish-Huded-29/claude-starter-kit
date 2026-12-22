# `.claude` Starter Kit — Faster, Leaner Claude Code + Antigravity

A drop-in `.claude/` + `CLAUDE.md` starter kit that makes **Claude Code** (and **Antigravity**) work faster, burn far fewer tokens, stay secure, and remember your project rules automatically — with zero manual setup per project.

> Looking for the full step-by-step guide (how to use, add, or delete commands, agents, rules, skills, hooks, and scripts)?
> **Read [HOW_TO_USE.md](HOW_TO_USE.md).**

---

## What It Does (Automatically)

Drop `.claude/`, `CLAUDE.md`, and `.claudeignore` into any project and open your first chat. Here is what happens automatically:

- **Auto-initializes on your first chat** — `SessionStart` runs `.claude/hooks/session-init.sh` to create/verify `.claude/kb.json`, detect your tech stack, and check/build your **Graphify** code map.
- **Persistent project memory (`kb.json`)** — Say *"remember ..."* and it saves the fact to `.claude/kb.json` via `kb-manager.py`. Say *"forget ..."* and it deletes it.
- **Graphify-first traversal** — Checks `graphify-out/graph.json` before broad searches so Claude jumps straight to the right files and symbols instead of scanning the whole repo.
- **Ponytail minimalism** — Reuses existing helpers and standard library features, makes the smallest clean edit, and avoids bloated rewrites or filler comments.
- **Smart effort & model routing** — Uses cheap/fast `haiku` for reading, searching, and Git/GitHub pushes, while reserving **your selected model** strictly for thinking, planning, coding, reviewing, and testing.
- **Built-in safety & formatting** — Blocks `.env`/secret access and destructive shell commands (`rm -rf /`, `curl | bash`, `sudo`), and auto-formats edited files when a formatter is installed.
- **One config for both tools** — Claude Code and Antigravity share the same `CLAUDE.md`, `.claude/kb.json`, and `graphify-out/`.

---

## How It Makes Claude Faster & Uses Less Tokens

| Mechanism | Without this starter | With this starter |
| --- | --- | --- |
| **Code search (Graphify)** | Greps broadly and opens many irrelevant files | Queries `graphify-out/graph.json` (`--budget 1500`) and reads only the exact files needed |
| **Context filtering (`.claudeignore`)** | Can pull in lockfiles, `node_modules/`, build outputs, logs | Skips noise automatically before it enters context |
| **Rules loading (`.claude/rules/`)** | Huge instruction files re-sent on every single message | `CLAUDE.md` stays short; detailed docs live in `rules/` and are loaded only when needed |
| **Model routing (`agents/`)** | Expensive model used even for `git status` or file lookups | `haiku` handles reading, exploring, and Git/GitHub ops; **your model** handles coding & thinking |
| **Minimal code (Ponytail)** | Over-engineered abstractions, extra helper files, verbose output | Reuses what exists, smallest working diff, concise responses |
| **Memory scripts (`kb-manager.py`)** | AI manually edits JSON and re-reads chat history | Deterministic Python script updates `.claude/kb.json` cleanly in one call |

---

## What's Inside

```text
.
├── CLAUDE.md                        # Short always-on rulebook
├── .claudeignore                    # Blocks noisy files from eating tokens
├── .gitignore                       # Ignores local overrides & graphify-out/
├── HOW_TO_USE.md                    # Complete beginner-friendly guide
├── README.md                        # Overview (this file)
└── .claude/
    ├── kb.json                      # Persistent project memory ("remember" / "forget")
    ├── settings.json                # Permissions, secret blocks & hooks
    ├── settings.local.json.example  # Template for personal local overrides
    ├── agents/                      # researcher & git-ops (haiku) + review/simplify/test (your model)
    ├── commands/                    # /onboard, /status, /pr-summary, /push, /kb
    ├── hooks/                       # session-init.sh, validate-bash.sh, auto-format.sh
    ├── rules/                       # On-demand reference docs (not auto-loaded)
    ├── scripts/                     # kb-manager.py
    └── skills/                      # code-review, explain-code, generate-tests, refactor-code, review-mr
```

---

## 30-Second Start

1. Copy `.claude/`, `CLAUDE.md`, and `.claudeignore` into your project root (and merge `.gitignore`).
2. Start chatting in **Claude Code** or **Antigravity** — bootstrap runs automatically.
3. Optional one-time installs on your computer:
   - **Graphify**: `pip install graphifyy`
   - **jq** (for safety/format hooks): `winget install jqlang.jq` / `brew install jq` / `sudo apt install jq`
   - **Ponytail plugin** *(optional — rules already work without it)*: run `/plugin marketplace add DietrichGebert/ponytail` then `/plugin install ponytail@ponytail` inside Claude Code.

For full usage examples, how to add or delete any command/agent/rule/skill/hook/script, and troubleshooting, see **[HOW_TO_USE.md](HOW_TO_USE.md)**.

---

## License

MIT — see [LICENSE](LICENSE).
