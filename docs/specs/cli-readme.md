# Spec: CLI + README

## Problem
Calculator function exists but isn't reachable from a shell. Need a friendly CLI and docs.

## Acceptance criteria
- `python -m hvac calc --length 5 --width 4 --height 3 --insulation average --climate hot --occupants 2` exits 0 with human summary
- `--json` flag → only JSON on stdout
- Argparse rejects bad enum values with exit 2
- README has Install, Usage, Examples sections (3 example invocations)
- Test references the `calc` subcommand
