---
description: Tester writes/runs tests; loops with engineer until green. Then reviewer does an independent review.
argument-hint: <slug>
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, Task
---

# /verify — make it green, then review it

Argument: `$ARGUMENTS` is the task slug.

## Phase 1 — Tests

Delegate to the **tester** subagent with this brief:

> 1. Read `docs/specs/$ARGUMENTS.md` and `docs/plans/$ARGUMENTS.md`.
> 2. Identify the test files relevant to the change (or create new ones in
>    `tests/` matching the repo's existing test layout).
> 3. Add at least one test per acceptance criterion. Tests must FAIL without
>    the new code — verify this by temporarily reverting the engineer's change
>    and re-running, OR by writing the test first and confirming it catches a
>    deliberate bug you introduce and revert.
> 4. Run the full test command from CLAUDE.md "Stack-specific notes".
> 5. Run lint/format/type-check too if defined.
> 6. If anything fails, delegate the fix to the **engineer** subagent with the
>    failing output. Re-run. Repeat up to 3 times.
> 7. If still failing after 3 cycles, return BLOCKED with the last failure log.

## Phase 2 — Independent review

Once Phase 1 returns OK, delegate to the **reviewer** subagent (must be a
fresh subagent, not the engineer or tester) with this brief:

> Run `git diff` against the merge-base with `main`. Review the diff for:
>
> - Correctness vs. the spec's acceptance criteria
> - Hardcoded secrets, keys, tokens, or credentials
> - Logging of PII or secrets
> - SQL injection, command injection, path traversal
> - Missing input validation on new public endpoints
> - Performance footguns (N+1 queries, sync calls in async code, unbounded loops)
> - Test quality: do the new tests actually exercise the new code path?
>
> Severity: **block** (must fix), **warn** (should fix), **nit** (cosmetic).
>
> If there are any **block** issues, send back to the **engineer** subagent
> with the specific findings. Engineer fixes, then reviewer re-checks. Max 2 rounds.
> If still failing after 2 rounds, return BLOCKED.

When verify completes, append to `.ai-engineer.log`:
`<ts> | $ARGUMENTS | verify | <ok|blocked> | <test count> tests, <review findings>`

Return status `ok` or `blocked` to the orchestrator.
