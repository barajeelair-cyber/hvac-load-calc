# Runbook — when the AI engineer gets stuck

This is what to check, in order, when you come back to a session and things
didn't fully drain.

## 1. Read `.ai-engineer.log`

Append-only. Each line is `<ts> | <slug> | <stage> | <ok|blocked|fail> | <summary>`.
Find the first `blocked` or `fail` and read the summary.

```bash
grep -E '(blocked|fail)' .ai-engineer.log | head
```

## 2. Read the `Result:` block in `BACKLOG.md`

Every `[BLOCKED]` task should have a `**Result:**` block underneath it
explaining the failing stage, error, and what the loop tried. If a task is
`[BLOCKED]` without one, something terminated the loop ungracefully — check
`.ai-engineer-runs.log` for the last raw output.

## 3. Common failure modes

### Loop never started
- `claude` CLI not on PATH → install Claude Code first.
- `run.sh` not executable → `chmod +x run.sh`.
- No `[ ]` tasks in BACKLOG.md → add a task, or change `[BLOCKED]` to `[ ]` after a fix.

### Stage failed: spec/plan
- "task too large" → split the task into smaller ones, mark old one `[DONE]` with a note.
- "missing context" → add a "Stack-specific notes" section to CLAUDE.md so future runs know your conventions, then re-open the task.

### Stage failed: implement
- Engineer hit the same error twice → read the BACKLOG `Result:` block. Usually a missing dependency, a typo in CLAUDE.md's test command, or an unfamiliar codebase pattern. Fix the underlying issue and re-open.

### Stage failed: verify (tests)
- Flaky tests → if the same suite fails twice on different lines, the suite is non-deterministic. Add a note to CLAUDE.md, mark the task `[ ]` again, and rerun.
- Tests that "pass against both old and new code" → the tester flagged this; rewrite the test before re-opening.

### Stage failed: verify (review)
- Reviewer found a real bug → the engineer's fix didn't close it within 2 rounds. Read the findings list and either fix manually or split into a follow-up task.

### Stage failed: ship
- "secrets detected in staged files" → check what's staged. Almost always a `.env` file. Add to `.gitignore`, mark task `[ ]`, rerun.
- "PAT expired / 403" → rotate your GitHub token. See `github-integration` skill if installed.
- "branch protection" → the destination branch is protected. Push to a different name or relax the protection.
- "non-fast-forward, real conflicts" → someone else pushed. Pull and rebase manually, then re-open the task.

### Loop ran out of budget
- The hard caps in CLAUDE.md (200 tool calls / task) tripped. Usually means the plan was too ambitious. Split the task.

## 4. Re-opening a `[BLOCKED]` task

Edit `BACKLOG.md` and change the task's state line from `[BLOCKED]` back to
`[ ]`. Leave the `Result:` block in place as history. Then re-run `./run.sh`.

## 5. Killing a run

The headless `claude -p` writes to stdout/stderr via tee. Ctrl-C kills it. The
loop is safe to interrupt — at worst you'll have a dirty working tree on a
feature branch. `git status` and decide whether to commit, stash, or reset.

## 6. Reviewing what shipped

PRs open against `main` but never auto-merge. Skim them like normal PRs.
Merge or close as appropriate.
