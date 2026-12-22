# How to Use the `.claude` Starter Kit

Think of this folder as a **brain and rulebook** you drop into any coding project.

Without it, Claude reads random huge files, forgets your preferences in every new chat, burns tokens on simple tasks like `git status`, and sometimes over-engineers simple code.

With this starter kit dropped into a project:
- It **sets itself up automatically** in your first chat.
- It **remembers** things you tell it (`kb.json`) and **forgets** them when you ask.
- It uses a **code map (Graphify)** instead of reading your whole codebase every time.
- It writes **minimal, clean code (Ponytail)** instead of bloated rewrites.
- It uses a **cheap/fast model (`haiku`)** for reading, searching, and Git/GitHub pushes — and keeps **your chosen model** strictly for thinking, planning, and coding.
- It works with **both Claude Code and Antigravity** from one single set of files.

> For a quick overview of what it does and how it saves tokens, see [README.md](README.md).

---

## Table of Contents

1. [Before You Start (One-Time Setup on Your Computer)](#1-before-you-start-one-time-setup-on-your-computer)
2. [How to Use This in a New Project (30 Seconds)](#2-how-to-use-this-in-a-new-project-30-seconds)
3. [What Happens Automatically on Your First Chat](#3-what-happens-automatically-on-your-first-chat)
4. [Complete Map of Every File & Folder](#4-complete-map-of-every-file--folder)
5. [How Each Part Works (Use, Add, Delete)](#5-how-each-part-works-use-add-delete)
   - [CLAUDE.md (Always-On Instructions)](#claudemd-always-on-instructions)
   - [kb.json (Project Memory: Remember & Forget)](#kbjson-project-memory-remember--forget)
   - [Commands (Slash Shortcuts You Type)](#commands-claudecommands)
   - [Agents (Mini Helpers with Specific Roles)](#agents-claudeagents)
   - [Rules (Reference Docs — Not Auto-Loaded)](#rules-clauderules)
   - [Skills (Step-by-Step Task Playbooks)](#skills-claudeskills)
   - [Hooks (Automatic Safety & Setup Scripts)](#hooks-claudehooks)
   - [Scripts (Deterministic Helper Tools)](#scripts-claudescripts)
   - [settings.json & settings.local.json](#settingsjson--settingslocaljson)
   - [.claudeignore & .gitignore](#claudeignore--gitignore)
6. [How Graphify & Ponytail Save Tokens](#6-how-graphify--ponytail-save-tokens)
7. [Using with Claude Code AND Antigravity Together](#7-using-with-claude-code-and-antigravity-together)
8. [FAQ & Troubleshooting](#8-faq--troubleshooting)

---

## 1. Before You Start (One-Time Setup on Your Computer)

You only do this **once on your computer** — not inside every project.

### What works with ZERO installs?
Just copying `.claude/`, `CLAUDE.md`, and `.claudeignore` into a project immediately enables:
- All rules, security blocks (`.env` protection), and token ignores (`.claudeignore`)
- Effort routing (`haiku` for reading/git, your model for coding)
- Ponytail minimalism rules (reuse existing code, smallest clean change)
- `kb.json` memory (requires Python 3, which most computers already have)

### What should you install once?

| Tool | Why you need it | Command to install | Required? |
| --- | --- | --- | --- |
| **Graphify** | Builds a lightweight map (`graphify-out/graph.json`) so Claude doesn't re-read your whole repo | `pip install graphifyy` *(or `uv tool install graphifyy`)* | Recommended |
| **jq** | Lets the safety hook (`validate-bash.sh`) and auto-format hook (`auto-format.sh`) read JSON safely | Windows: `winget install jqlang.jq`<br>macOS: `brew install jq`<br>Linux: `sudo apt install jq` | Recommended |
| **Ponytail plugin** | Adds a live cost/token tracking band and `/ponytail-*` commands inside Claude Code | Send as **two separate prompts** in Claude Code:<br>1. `/plugin marketplace add DietrichGebert/ponytail`<br>2. `/plugin install ponytail@ponytail` | Optional *(the rules already work without it)* |

---

## 2. How to Use This in a New Project (30 Seconds)

1. **Download/clone** this repo from GitHub (or keep a local copy).
2. **Copy** these into the root folder of your new project:
   - `.claude/` (the whole folder)
   - `CLAUDE.md`
   - `.claudeignore`
3. If your project already has a `.gitignore`, add these lines to it (otherwise copy `.gitignore` too):
   ```gitignore
   CLAUDE.local.md
   .claude/settings.local.json
   graphify-out/
   ```
4. **Open the project in Claude Code** (or Antigravity) and start chatting. You do **not** need to run any setup script manually.

---

## 3. What Happens Automatically on Your First Chat

The moment you open a chat in **Claude Code**, two things happen silently:

1. Claude reads **`CLAUDE.md`** and **`.claude/settings.json`**.
2. The **`SessionStart`** event runs **`.claude/hooks/session-init.sh`**, which:
   - Checks that `.claude/kb.json` exists (creates it if missing, fills in project name & timestamp).
   - Scans root files to detect your tech stack (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.).
   - Checks if `graphify-out/graph.json` exists:
     - If **missing** and `graphify` is installed → tells Claude to build it right away (`graphify .`).
     - If **present** → tells Claude to query the graph first instead of scanning every file.
   - Reminds Claude to follow Graphify-first traversal, Ponytail minimalism, and low-effort routing.

From your **second chat onward**, the graph and `kb.json` are already ready, so startup is instant.

---

## 4. Complete Map of Every File & Folder

```text
your-project/
├── CLAUDE.md                        # Main rulebook (auto-loaded in every chat)
├── .claudeignore                    # Files Claude is told to skip (saves tokens)
├── .gitignore                       # Files Git should not commit
├── LICENSE                          # MIT License
├── README.md                        # Quick overview & token-efficiency summary
├── HOW_TO_USE.md                    # This complete guide
└── .claude/
    ├── kb.json                      # Memory file: stores what you say "remember ..."
    ├── settings.json                # Shared permissions, blocked files, & hooks
    ├── settings.local.json.example  # Template for your personal overrides (not committed)
    ├── README.md                    # Short quick-reference for this folder
    │
    ├── agents/                      # Specialized sub-assistants
    │   ├── researcher.md            # Reads & searches code (haiku = cheap/fast)
    │   ├── git-ops.md               # Git status, diff, commit, push (haiku = cheap/fast)
    │   ├── code-reviewer.md         # Reviews code & security (uses YOUR model)
    │   ├── code-simplifier.md       # Cleans up over-complicated code (uses YOUR model)
    │   └── test-writer.md           # Writes tests (uses YOUR model)
    │
    ├── commands/                    # Slash shortcuts you type (e.g. /push)
    │   ├── onboard.md               # /onboard — explain this codebase quickly
    │   ├── status.md                # /status — git state + KB count + graph status
    │   ├── pr-summary.md            # /pr-summary — draft a PR description
    │   ├── push.md                  # /push — review, confirm, commit & push to GitHub
    │   └── kb.md                    # /kb — view, add, or delete memories in kb.json
    │
    ├── hooks/                       # Scripts Claude Code runs automatically on events
    │   ├── session-init.sh          # Runs at chat start (bootstrap KB + check graphify)
    │   ├── validate-bash.sh         # Runs BEFORE any shell command (blocks dangerous ones)
    │   └── auto-format.sh           # Runs AFTER editing a file (formats if formatter exists)
    │
    ├── rules/                       # Detailed guides (NOT auto-loaded = zero wasted tokens)
    │   ├── code-style.md            # Naming & code clarity conventions
    │   ├── effort-routing.md        # Explains which tasks use haiku vs your model
    │   ├── git.md                   # Commit & branch rules
    │   ├── graphify-and-ponytail.md # Full Graphify & Ponytail usage guide
    │   ├── security.md              # Security checklist
    │   └── testing.md               # Testing guidelines
    │
    ├── scripts/                     # Small programs Claude calls directly
    │   └── kb-manager.py            # Safely reads, adds, and deletes entries in kb.json
    │
    └── skills/                      # Deeper playbooks (loaded only when task matches)
        ├── code-review/SKILL.md     # "review my changes"
        ├── explain-code/SKILL.md    # "explain how auth works"
        ├── generate-tests/SKILL.md  # "write tests for payments"
        ├── refactor-code/SKILL.md   # "refactor this function"
        └── review-mr/SKILL.md       # "review this PR/MR"
```

---

## 5. How Each Part Works (Use, Add, Delete)

### `CLAUDE.md` (Always-On Instructions)
- **What it is**: The **only** markdown file Claude automatically reads in full on every chat.
- **What to put here**: Only short, must-follow rules (bootstrap, `kb.json`, Graphify, Ponytail, effort routing, security).
- **What NOT to put here**: Huge tutorials, long style guides, or API docs — put those in `.claude/rules/` instead so you don't pay tokens for them on every single message.

---

### `kb.json` (Project Memory: Remember & Forget)
- **What it is**: A simple JSON file (`.claude/kb.json`) that stores facts, preferences, and decisions about the current project.
- **How to use it in chat (just speak normally)**:
  - You say: *"Remember that we use pnpm, not npm."*
    → Claude runs `kb-manager.py add` and confirms: `Saved as kb-001`.
  - You say: *"Remember our API runs on port 8080."*
    → Claude saves it as `kb-002`.
  - You say: *"Forget the pnpm rule."* (or *"Forget kb-001."*)
    → Claude runs `kb-manager.py forget` and deletes `kb-001` from `.claude/kb.json`.
  - You type: **`/kb`** → Shows what is currently saved.
- **Manual terminal commands** (optional, same script):
  ```bash
  python3 .claude/scripts/kb-manager.py list
  python3 .claude/scripts/kb-manager.py add "Use pnpm, not npm" --key "pkg" --tags "tooling"
  python3 .claude/scripts/kb-manager.py forget "pnpm"
  ```
  *(On Windows, if `python3` doesn't work, use `python`.)*
- **Important**: Never save passwords, API keys, or `.env` values in `kb.json`.

---

### Commands (`.claude/commands/`)
Commands are **shortcuts you type with a `/`**.

| Command | When you use it | Model used |
| --- | --- | --- |
| `/onboard` | First time in a repo, or asking how a folder works | `haiku` (low effort) |
| `/status` | Quick check of git branch, changed files, KB count, and graphify status | `haiku` (low effort) |
| `/pr-summary` | Write a clean Pull Request description from your git diff | `haiku` (low effort) |
| `/push` | Review changed files, ask your confirmation, commit, and push to GitHub | `haiku` (low effort) |
| `/kb` | View, add, or delete memories in `.claude/kb.json` | Default |

- **How to add a new command**:
  Create `.claude/commands/deploy.md`:
  ```markdown
  ---
  description: Check build and prepare deployment.
  ---

  Steps to run for: $ARGUMENTS
  1. Run tests.
  2. Summarize anything that failed.
  ```
  Now typing `/deploy` works immediately!
- **How to delete a command**:
  Simply delete `.claude/commands/<name>.md` (and remove its name from the Quick Reference line in `CLAUDE.md` if listed).

---

### Agents (`.claude/agents/`)
Agents are **mini assistants** with restricted tools and an optional model override.

| Agent | Job | Model | Why |
| --- | --- | --- | --- |
| `researcher` | Search & explain code (read-only) | `haiku` | Cheap & fast for reading |
| `git-ops` | Git status, diffs, commits, PRs, push | `haiku` | Cheap & fast for GitHub work |
| `code-reviewer` | Spot bugs, risks, security issues | **Your model** | Needs strong reasoning |
| `code-simplifier` | Remove bloat & simplify code | **Your model** | Needs coding judgment |
| `test-writer` | Write focused tests | **Your model** | Needs coding accuracy |

- **Golden rule for models**:
  - Put `model: haiku` **only** on agents that just read, search, or run simple git commands.
  - **Do NOT put any `model:` line** on coding, reviewing, or thinking agents — omitting it tells Claude Code to use **only the model you picked**.
- **How to add a new agent**:
  Create `.claude/agents/sql-helper.md`:
  ```markdown
  ---
  name: sql-helper
  description: Helps review and optimize SQL queries.
  tools: Read, Grep, Glob
  # Leave model: blank so it inherits YOUR selected model!
  ---

  Explain what this SQL query does and suggest safe optimizations.
  ```
- **How to delete an agent**:
  Delete `.claude/agents/<name>.md` and make sure no command in `.claude/commands/` references it.

---

### Rules (`.claude/rules/`)
- **What they are**: Longer reference notes (`code-style.md`, `git.md`, `security.md`, `testing.md`, `effort-routing.md`, `graphify-and-ponytail.md`).
- **Key concept**: They are **NOT auto-loaded**. This saves thousands of tokens on every chat.
- **How to use them**: Reference one only when relevant — for example: *"Write tests following `.claude/rules/testing.md`."*
- **How to add a rule**: Create `.claude/rules/<topic>.md`.
- **How to delete a rule**: Delete the file. (If a rule is so important Claude must *always* remember it, put a 1-line summary in `CLAUDE.md`.)

---

### Skills (`.claude/skills/`)
Skills are **detailed playbooks** stored in `.claude/skills/<name>/SKILL.md`. Unlike commands (which you type with `/`), skills trigger automatically when your prompt matches what they do.

| Skill | Example prompt that triggers it |
| --- | --- |
| `code-review` | *"Review my changes before I commit"* |
| `explain-code` | *"Explain how the login flow works"* |
| `generate-tests` | *"Generate unit tests for `billing.ts`"* |
| `refactor-code` | *"Refactor this module to be cleaner"* |
| `review-mr` | *"Review this merge request"* |

- **How to add a skill**:
  Create `.claude/skills/api-docs/SKILL.md`:
  ```markdown
  ---
  name: api-docs
  description: Generate or update API endpoint documentation when routes change.
  ---

  1. Find changed routes.
  2. Update the docs matching existing format.
  ```
- **How to delete a skill**: Delete the entire `.claude/skills/<name>/` folder.

---

### Hooks (`.claude/hooks/`)
Hooks are shell scripts that run **automatically** when Claude Code performs an event. They are registered in `.claude/settings.json`.

| Hook | Trigger Event | What it does |
| --- | --- | --- |
| `session-init.sh` | `SessionStart` (chat opens) | Initializes `kb.json`, detects stack, checks `graphify-out/graph.json` |
| `validate-bash.sh` | `PreToolUse` (before `Bash`) | Blocks dangerous commands (`rm -rf /`, `mkfs`, `curl \| bash`, etc.) |
| `auto-format.sh` | `PostToolUse` (after `Edit`/`Write`) | Auto-formats the edited file if a formatter (`prettier`, `ruff`, `gofmt`, etc.) is installed |

- **How to add a hook**:
  1. Create `.claude/hooks/my-hook.sh`.
  2. Register it under `"hooks"` in `.claude/settings.json`.
- **How to delete a hook**:
  1. **First**, remove its entry from `.claude/settings.json` (so Claude doesn't try to run a missing file).
  2. **Then**, delete `.claude/hooks/<name>.sh`.

---

### Scripts (`.claude/scripts/`)
- **What they are**: Small helper programs Claude runs directly so it doesn't waste tokens doing repetitive edits by hand.
- Currently included: **`kb-manager.py`** (manages `.claude/kb.json`).
- **How to add a script**:
  1. Put it in `.claude/scripts/`.
  2. Optionally add `"Bash(python3 .claude/scripts/<name>.py:*)"` to `permissions.allow` in `.claude/settings.json`.
- **How to delete a script**: Delete it from `.claude/scripts/` and remove any references in `CLAUDE.md`, `commands/`, `hooks/`, and `settings.json`.

---

### `settings.json` & `settings.local.json`
- **`.claude/settings.json`** *(committed to Git — shared with your team)*:
  - `permissions.allow` — commands Claude can run without asking every time (`git status`, `graphify`, `kb-manager.py`).
  - `permissions.deny` — hard-blocked files and commands (`.env`, `.env.*`, `secrets/`, `rm -rf`, `sudo`, `curl | bash`).
  - `hooks` — connects events to scripts in `.claude/hooks/`.
- **`.claude/settings.local.json`** *(gitignored — ONLY on your laptop)*:
  - Copy `.claude/settings.local.json.example` to `.claude/settings.local.json` if you want personal permissions/flags that shouldn't be pushed to GitHub.

---

### `.claudeignore` & `.gitignore`
- **`.claudeignore`**: Tells Claude **not to waste tokens** reading `node_modules/`, `dist/`, `build/`, lockfiles (`package-lock.json`, `yarn.lock`), logs, databases, or `.env` files.
- **`.gitignore`**: Tells **Git** not to push personal overrides (`CLAUDE.local.md`, `.claude/settings.local.json`) or the auto-generated `graphify-out/` folder.

---

## 6. How Graphify & Ponytail Save Tokens

### Graphify (less reading)
- **Without Graphify**: *"Where is auth handled?"* → Claude runs broad searches and opens 15 files → **heavy token burn**.
- **With Graphify**: Claude queries `graphify query "where is auth handled" --budget 1500` → gets the exact connected files and symbols → reads only those 2 files.
- After big code changes (new/deleted/renamed modules), run `graphify update` so the map stays accurate.

### Ponytail (less writing)
- **Without Ponytail**: You ask for a tiny fix → Claude creates 3 new helper files, adds extra abstractions, and rewrites working code.
- **With Ponytail**: Claude reuses existing helpers and standard library features, edits only what's needed, and skips filler comments and dead code.

---

## 7. Using with Claude Code AND Antigravity Together

You don't need two separate configs:
- **Claude Code** reads `CLAUDE.md`, `.claude/settings.json`, hooks, commands, agents, and skills automatically.
- **Antigravity** reads the exact same `CLAUDE.md`, `.claude/kb.json`, and `graphify-out/` folder as project context.

Whatever you save with *"remember ..."* or build with Graphify is available to **both**.

---

## 8. FAQ & Troubleshooting

**Q: `kb-manager.py` says `python3` is not found on Windows.**
A: Use `python` instead of `python3` (the `session-init.sh` hook already checks both automatically).

**Q: Why didn't Graphify build automatically?**
A: Check if it is installed by running `graphify --help` in your terminal. If not, install it once with `pip install graphifyy`.

**Q: Does `kb.json` ever commit my passwords or API keys?**
A: No — `CLAUDE.md` forbids storing secrets in `kb.json`, and `.claude/settings.json` hard-blocks reading/editing `.env` and `secrets/`.

**Q: Can I remove a command/agent/skill I don't need?**
A: Yes! Delete its file (or folder for skills). For **hooks**, remove it from `.claude/settings.json` first, then delete the `.sh` file.

**Q: How do I know coding tasks use the model I selected?**
A: `code-reviewer.md`, `code-simplifier.md`, and `test-writer.md` intentionally have **no `model:` line**, so Claude Code always inherits whatever model you chose. Only `researcher.md` and `git-ops.md` use `model: haiku` for cheap reading and git work.

**Q: Do I need to update this repo for every project?**
A: No. Keep this repo as your clean master copy on GitHub. Copy `.claude/`, `CLAUDE.md`, and `.claudeignore` into each new project — `session-init.sh` and `kb.json` handle the rest automatically.

---

## License

MIT — see [LICENSE](LICENSE).
