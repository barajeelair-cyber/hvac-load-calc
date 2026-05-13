---
description: SRE commits, pushes the feature branch, and opens a PR.
argument-hint: <slug>
allowed-tools: Read, Bash, Task
---

# /ship — commit, push, open PR

Argument: `$ARGUMENTS` is the task slug.

Delegate to the **sre** subagent with this brief:

> 1. Verify current branch is `feature/$ARGUMENTS`. If on `main`/`master`/etc,
>    abort with BLOCKED.
> 2. Run `git status` and `git diff --stat`. Confirm there are changes to commit.
> 3. Re-run the test command from CLAUDE.md "Stack-specific notes" to make sure
>    the tree is still green right before commit. If it fails, return BLOCKED.
> 4. Stage changes:
>    ```bash
>    git add -A
>    ```
>    Then run `git diff --cached --name-only` and confirm no files match
>    secret patterns (`.env*`, `*.pem`, `*credentials*`, `*secret*`,
>    `id_rsa*`, `*.key`). If any do, unstage them and return BLOCKED.
> 5. Commit with a Conventional Commit message derived from the BACKLOG title:
>    ```
>    <type>(<scope>): <short summary>
>
>    <body — what changed and why, 2–4 lines>
>    ```
>    Where `<type>` is `feat`/`fix`/`docs`/`chore`/`refactor` etc.
> 6. Push the branch:
>    ```bash
>    git push -u origin feature/$ARGUMENTS
>    ```
>    If push fails because the remote rejects (e.g. PAT expired, branch
>    protection), return BLOCKED with the exact error.
> 7. Open a PR using `gh` if available:
>    ```bash
>    gh pr create --fill --base main --head feature/$ARGUMENTS
>    ```
>    Capture the PR URL.
> 8. If `gh` is not installed, print the compare URL and return it as the PR URL.
> 9. **Do not merge.** The human decides.
> 10. If the BACKLOG task is tagged `[NO_DEPLOY]`, stop here.
> 11. Otherwise, if a `deploy` command exists in CLAUDE.md or `package.json`
>     scripts, the human still has to approve — DO NOT deploy unattended.

When sre returns, append to `.ai-engineer.log`:
`<ts> | $ARGUMENTS | ship | <ok|blocked> | <branch> -> <pr url or 'no pr'>`

Return status `ok` or `blocked` to the orchestrator, plus the PR URL and branch name.
