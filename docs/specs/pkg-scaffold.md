# Spec: Scaffold the hvac Python package

## Problem
We need a runnable package skeleton so later tasks (calculator, CLI) have a place to land.

## Acceptance criteria
- `python -m hvac` prints a one-line banner with the version
- `pytest -q` reports at least 1 passing test
- `hvac/__init__.py` exposes `__version__`

## Out of scope
- The cooling load calc itself (next task)
- argparse subcommand wiring (third task)

## Affected surfaces
- New: `hvac/__init__.py`, `hvac/__main__.py`, `tests/__init__.py`, `tests/test_smoke.py`, `requirements.txt`

## Decisions
- `__version__ = "0.1.0"` — semver, will bump on first real feature
- Banner is plain text so future CLI subcommands can layer on without rewriting
