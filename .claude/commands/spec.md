---
description: Architect-led spec for one BACKLOG task. Produces docs/specs/<slug>.md.
argument-hint: <slug>
allowed-tools: Read, Write, Grep, Glob, Task
---

# /spec — write the spec

Argument: `$ARGUMENTS` is the task slug.

Delegate to the **architect** subagent with this brief:

> Read the task in `BACKLOG.md` whose slug is `$ARGUMENTS`. Inspect the
> existing repo to understand stack, conventions, and what already exists.
> Produce `docs/specs/$ARGUMENTS.md` containing:
>
> 1. **Problem.** One paragraph — what is being solved and for whom.
> 2. **Acceptance criteria.** Bullet list copied/refined from the BACKLOG entry.
>    Every criterion must be checkable (testable or observable).
> 3. **Out of scope.** What this task explicitly does NOT do, so the engineer
>    doesn't sprawl.
> 4. **Affected surfaces.** Files, modules, routes, schemas, env vars that
>    will likely change. Be specific to this repo (paths, not generic types).
> 5. **Open questions.** Decisions you made and why, plus any unknowns.
>    Resolve unknowns by making a reasonable default and flagging it.
> 6. **Risks.** Things that could break (perf, security, backward compat).
>
> Keep the spec under ~400 words. If after reading the repo the task is
> impossible or contradicts existing architecture, write the spec anyway
> with a top "BLOCKED" section explaining why, and exit with status BLOCKED.

When the architect returns, append to `.ai-engineer.log`:
`<ts> | $ARGUMENTS | spec | <ok|blocked> | <summary>`

Return status `ok` or `blocked` to the orchestrator.
