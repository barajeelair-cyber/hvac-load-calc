#!/usr/bin/env bash
# run.sh — kick off the autonomous AI engineer loop.
# Runs Claude Code in headless mode against the BACKLOG until drained.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

# Per-run log (append-only). Each stage also writes structured lines to .ai-engineer.log
LOG="$ROOT/.ai-engineer-runs.log"
echo "=== run started $(date -u +%Y-%m-%dT%H:%M:%SZ) ===" | tee -a "$LOG"

# Sanity checks
if ! command -v claude >/dev/null 2>&1; then
  echo "error: claude CLI not found on PATH. Install Claude Code first." | tee -a "$LOG"
  exit 1
fi

if [[ ! -f BACKLOG.md ]]; then
  echo "error: BACKLOG.md missing. Run from the workflow root." | tee -a "$LOG"
  exit 1
fi

# Count open tasks — exit early if nothing to do
OPEN=$(grep -cE '^\*\*State:\*\* \[ \]' BACKLOG.md || true)
if [[ "$OPEN" -eq 0 ]]; then
  echo "no open tasks in BACKLOG.md — nothing to do." | tee -a "$LOG"
  exit 0
fi
echo "found $OPEN open task(s). draining backlog..." | tee -a "$LOG"

# Flags:
#   -p              headless / non-interactive
#   --output-format stream-json gives us a parseable event stream for logging
#   --permission-mode acceptEdits   — auto-accept file edits (CLAUDE.md guardrails still apply)
#   --dangerously-skip-permissions  — only set this if you've reviewed CLAUDE.md and accept the risk
#
# We invoke the /build slash command, which runs the full pipeline for one
# task and then re-invokes itself until BACKLOG is drained.

claude -p "/build" \
  --output-format stream-json \
  --permission-mode acceptEdits \
  2>&1 | tee -a "$LOG"

echo "=== run finished $(date -u +%Y-%m-%dT%H:%M:%SZ) ===" | tee -a "$LOG"
