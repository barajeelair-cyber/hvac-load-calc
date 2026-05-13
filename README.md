# hvac-load-calc

A small Python CLI that estimates the cooling load of a room and the recommended
AC unit size in tons. Built end-to-end by an autonomous AI engineering workflow
(`.claude/` + `CLAUDE.md` + `BACKLOG.md`).

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python -m hvac --help
python -m hvac calc --help
```

The `calc` subcommand takes room dimensions in metres, an insulation quality,
a climate zone, and an occupant count, and prints the estimated cooling load
in BTU/hr plus a recommended AC unit size (rounded up to the nearest 0.25 ton).

| Argument | Choices | Notes |
|---|---|---|
| `--length` / `--width` / `--height` | positive float | metres |
| `--insulation` | `poor` / `average` / `good` | |
| `--climate` | `temperate` / `hot` / `very_hot` | |
| `--occupants` | int ≥ 0 | default 0 |
| `--json` | flag | JSON-only output |

## Examples

Office room, 5×4×3 m, average insulation, hot climate, 2 people:

```bash
python -m hvac calc --length 5 --width 4 --height 3 \
  --insulation average --climate hot --occupants 2
# Cooling load: 43,200 BTU/hr — recommended 3.75 tons
```

Same room as JSON:

```bash
python -m hvac calc --length 5 --width 4 --height 3 \
  --insulation average --climate hot --occupants 2 --json
# {"btu_per_hour": 43200.0, "recommended_tons": 3.75}
```

Small server closet in the desert, 2×2×2.5 m, good insulation, very hot:

```bash
python -m hvac calc --length 2 --width 2 --height 2.5 \
  --insulation good --climate very_hot
```

## Test

```bash
pytest -q
```

## How this repo was built

Every commit on a `feature/<slug>` branch and every entry in `BACKLOG.md` was
produced by the AI engineer workflow shipped in `.claude/`. The pipeline runs
architect → engineer → tester → reviewer → sre subagents per task. See
`docs/runbook.md` if you want to extend the backlog and run another round.
