---
description: Architect-led implementation plan for one task. Produces docs/plans/<slug>.md.
argument-hint: <slug>
allowed-tools: Read, Write, Grep, Glob, Task
---

# /plan — write the implementation plan

Argument: `$ARGUMENTS` is the task slug.

Delegate to the **architect** subagent with this brief:

> Read `docs/specs/$ARGUMENTS.md` and the relevant existing source code.
> Produce `docs/plans/$ARGUMENTS.md` as a **numbered list of atomic steps**.
>
> Rules for the plan:
>
> - Each step must be small enough to ship as one commit.
> - Each step lists: the files to create/edit, the change in one sentence,
>   and what test (new or existing) will verify it.
> - The plan must end with a "Done when" checklist mirroring the spec's
>   acceptance criteria — the engineer ticks each as it lands.
> - The plan must include at least one explicit testing step before the
>   "Done when" checklist.
> - Order steps so the repo compiles/runs after every step (no broken-in-the-middle states).
> - Surface any ADR you'd write to `docs/decisions/` — even a one-line "decided X over Y because Z".
>
> Total plan length: aim for 5–15 steps. If the work needs more, propose
> splitting the BACKLOG task into smaller ones and exit with status BLOCKED:
> "task too large, suggest splitting into: …"

When the architect returns, append to `.ai-engineer.log`:
`<ts> | $ARGUMENTS | plan | <ok|blocked> | <step count>`

Return status `ok` or `blocked` to the orchestrator.
