# Graphify & Ponytail Efficiency Rules

## Graphify (Token-Efficient Traversal)

- **Always check `graphify-out/graph.json` first** before broad `Grep`, `Glob`, or multi-file reading sweeps.
- Use targeted commands:
  - `graphify query "<question>" --budget 1500` — broad context within a token cap
  - `graphify query "<question>" --dfs` — trace a specific call path
  - `graphify path "<A>" "<B>"` — shortest path between two modules/concepts
  - `graphify explain "<symbol>"` — focused node summary
- After structural code changes (new/deleted/refactored modules), run `graphify update` so the graph stays fresh.
- First chat auto-init: if `graphify-out/graph.json` is missing and `graphify` CLI is installed, build it automatically.

Install (one-time per machine):
```bash
pip install graphifyy
# or: uv tool install graphifyy
```

## Ponytail (Minimalism & Zero Bloat)

Core philosophy: *the best code is the code you never wrote.*

1. **Reuse first**: check existing helpers, standard library, and native platform features before writing new code.
2. **Smallest change wins**: edit only what is strictly required for the task. No speculative abstractions, no unused params, no filler comments.
3. **Avoid over-engineering**: don't introduce new dependencies, wrappers, or frameworks for simple one-off logic.
4. **Stay honest & concise**: report what changed, what was verified, and any real risk — skip fluff.

Install the Ponytail plugin inside Claude Code (optional, adds tracking band & `/ponytail-*` commands):
```text
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```
*(Send those as two separate prompts in Claude Code.)*
