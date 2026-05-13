---
description: Engineer-led implementation on a feature branch.
argument-hint: <slug>
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, Task
---

# /implement — write the code

Argument: `$ARGUMENTS` is the task slug.

Pre-flight (you, the orchestrator, do this before delegating):

1. Confirm the current branch is **not** `main`/`master`/`develop`/`production`.
   If it is, run:
   ```bash
   git checkout -b feature/$ARGUMENTS
   ```
   If a branch by that name exists, check it out and pull. If it has uncommitted
   work from a previous failed run, stash with a label and continue.
2. Confirm `docs/plans/$ARGUMENTS.md` exists. If not, return BLOCKED.

Then delegate to the **engineer** subagent with this brief:

> Implement `docs/plans/$ARGUMENTS.md` step by step. For each step:
>
> 1. Read the affected files first.
> 2. Make the change.
> 3. Run a quick syntax / type / lint check appropriate to the stack
>    (see "Stack-specific notes" in CLAUDE.md).
> 4. Move to the next step.
>
> Constraints:
> - Match the repo's existing conventions (naming, import style, error handling).
> - Don't refactor code unrelated to your steps.
> - Don't commit yet — that's the SRE's job. Just leave the working tree dirty.
> - If a step turns out wrong (e.g. the plan was based on a stale file), update
>   `docs/plans/$ARGUMENTS.md` to reflect what you actually did, and keep going.
> - If you hit something you genuinely can't solve in 2 attempts, stop and return
>   BLOCKED with the file, the error, and what you tried.

When the engineer returns:
- Append to `.ai-engineer.log`:
  `<ts> | $ARGUMENTS | implement | <ok|blocked> | <files changed count>`
- Return status `ok` or `blocked` to the orchestrator.
