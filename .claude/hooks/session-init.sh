#!/usr/bin/env bash
#
# SessionStart Hook - Automatic Project Bootstrap
# Runs automatically at the start of every Claude Code session.
#
# Responsibilities:
# 1. Ensure .claude/kb.json exists and has project metadata populated.
# 2. Detect project tech stack (informational summary for Claude).
# 3. Check graphify availability and whether graphify-out/graph.json exists.
# 4. Remind Claude to use graphify-first traversal, ponytail minimalism,
#    low effort for reading/git ops, and user's selected model for coding/thinking.
#

set -u

PROJECT_DIR="${CLAUDE_PROJECT_DIR:-$(pwd)}"
cd "$PROJECT_DIR" 2>/dev/null || exit 0

KB_FILE=".claude/kb.json"
KB_SCRIPT=".claude/scripts/kb-manager.py"
GRAPH_FILE="graphify-out/graph.json"

# 1. Pick Python executable (python3 preferred, fallback to python)
PY=""
if command -v python3 >/dev/null 2>&1; then
  PY="python3"
elif command -v python >/dev/null 2>&1; then
  PY="python"
fi

# 2. Ensure .claude/kb.json exists and is initialized
if [ -n "$PY" ] && [ -f "$KB_SCRIPT" ]; then
  "$PY" "$KB_SCRIPT" init --file "$KB_FILE" >/dev/null 2>&1 || true
elif [ ! -f "$KB_FILE" ]; then
  mkdir -p .claude
  cat > "$KB_FILE" << 'EOF'
{
  "schema_version": 1,
  "project": {
    "name": "",
    "stack": [],
    "initialized_at": null,
    "last_updated": null
  },
  "preferences": {
    "read_and_git_effort": "low",
    "coding_and_thinking_effort": "user-selected",
    "use_graphify": true,
    "use_ponytail": true
  },
  "entries": []
}
EOF
fi

# 3. Detect tech stack markers
STACK=()
[ -f "package.json" ] && STACK+=("node/js")
[ -f "tsconfig.json" ] && STACK+=("typescript")
[ -f "pyproject.toml" ] || [ -f "requirements.txt" ] && STACK+=("python")
[ -f "go.mod" ] && STACK+=("go")
[ -f "Cargo.toml" ] && STACK+=("rust")
[ -f "Gemfile" ] && STACK+=("ruby")
[ -f "mix.exs" ] && STACK+=("elixir")

STACK_STR="none detected"
if [ ${#STACK[@]} -gt 0 ]; then
  STACK_STR=$(IFS=', '; echo "${STACK[*]}")
fi

# 4. Graphify status
GRAPH_STATUS="MISSING"
if [ -f "$GRAPH_FILE" ]; then
  GRAPH_STATUS="READY ($GRAPH_FILE)"
fi

GRAPHIFY_CMD="NOT INSTALLED"
if command -v graphify >/dev/null 2>&1; then
  GRAPHIFY_CMD="INSTALLED"
fi

# 5. Output concise bootstrap context for Claude
echo "[session-init] stack=$STACK_STR | kb=$KB_FILE | graphify_cli=$GRAPHIFY_CMD | graph=$GRAPH_STATUS"
if [ "$GRAPH_STATUS" = "MISSING" ]; then
  if [ "$GRAPHIFY_CMD" = "INSTALLED" ]; then
    echo "[action] graphify-out/graph.json is missing. On this first chat, run /graphify . (or graphify .) to build the code graph before broad codebase exploration."
  else
    echo "[action] graphify CLI not found. Tell the user once (optional): pip install graphifyy (or uv tool install graphifyy) to enable automatic graph traversal."
  fi
else
  echo "[action] graphify-out/graph.json exists. Always query graphify first (graphify query \"...\" --budget 1500) before broad grep/glob sweeps."
fi

exit 0
