---
description: Drain the BACKLOG.md autonomously. Runs the full spec→plan→implement→verify→ship pipeline for each open task.
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, Task
---

# /build — autonomous engineering loop

You are running unattended. Follow this loop exactly until `BACKLOG.md` has
zero open `[ ]` tasks left.

## Loop

1. **Pick the next task.**
   Read `BACKLOG.md`. Find the topmost task whose `**State:**` line is `[ ]`.
   If there are none, print "BACKLOG drained" and STOP.

2. **Mark it WIP.**
   Flip its state from `[ ]` to `[WIP]` in `BACKLOG.md`.
   Derive a slug from the task title (lowercase, kebab-case, max 40 chars).
   Append a line to `.ai-engineer.log`:
   `<ISO-timestamp> | <slug> | build | start | <task title>`

3. **Run the pipeline.** Invoke each command in order. If any returns a status
   indicating the task should be blocked, jump to step 4b.

   - `/spec <slug>`       — architect produces `docs/specs/<slug>.md`
   - `/plan <slug>`       — architect produces `docs/plans/<slug>.md`
   - `/implement <slug>`  — engineer writes code on `feature/<slug>`
   - `/verify <slug>`     — tester runs and fixes until green (max 3 cycles)
   - `/ship <slug>`       — sre commits, pushes, opens PR

4. **Close the task.**
   a. If everything succeeded, flip `[WIP]` → `[DONE]` in `BACKLOG.md` and
      append a `**Result:**` block beneath the task with:
        - branch name
        - PR URL (or "no PR — local only")
        - files changed (one line summary)
        - tests added/updated
   b. If a stage signaled BLOCKED, flip `[WIP]` → `[BLOCKED]` and append a
      `**Result:**` block with the failing stage, error, and what a human
      would need to decide. DO NOT abort the loop.

5. **Loop back to step 1.**

## Budget enforcement

You are responsible for your own caps. Before invoking each stage, check the
total tool calls used so far for this task. If the per-task cap (200) is
exceeded, jump straight to step 4b with reason "budget exceeded".

## Stage delegation

Each `/spec`, `/plan`, `/implement`, `/verify`, `/ship` command spawns a
specialized subagent. You orchestrate; the subagents do. Do NOT do their
work yourself — invoke them.

## Stop conditions

Stop the loop only when:
- All BACKLOG tasks are `[DONE]` or `[BLOCKED]`, or
- The same task fails three times in a row across runs (check `.ai-engineer.log`
  for prior `[BLOCKED]` entries on the same slug)

When you stop, print a one-paragraph summary to stdout: how many tasks were
attempted, how many shipped, how many blocked, and the slug of each blocked task.
