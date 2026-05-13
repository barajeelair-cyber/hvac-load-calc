# Backlog

## TASK: Scaffold the hvac Python package

**State:** [DONE]

**Result:**
- Branch: feature/pkg-scaffold
- Files: hvac/__init__.py, hvac/__main__.py, tests/test_smoke.py, requirements.txt
- Tests: 2 passing

**Description:**
Set up the project skeleton: empty `hvac/__init__.py` with version string, a placeholder `hvac/__main__.py` entry point that prints a banner, `requirements.txt` (just pytest), and a single smoke test that the package imports.

**Acceptance criteria:**
- `python -m hvac` prints a one-line banner with the version
- `pip install -r requirements.txt && pytest -q` shows at least 1 test passing
- `hvac/__init__.py` exposes `__version__`

---

## TASK: Implement cooling load calculator

**State:** [DONE]

**Result:**
- Branch: feature/cooling-calc
- Files: hvac/calc.py, tests/test_calc.py
- Tests: 16 new (18 total), all passing

**Description:**
Add `hvac/calc.py` with a pure function `compute_cooling_load(length_m, width_m, height_m, insulation, climate, occupants)` returning a dict with `btu_per_hour` and `recommended_tons`. Insulation is one of `{"poor","average","good"}`. Climate is one of `{"temperate","hot","very_hot"}`. The formula multiplies room volume by a base factor, applies insulation and climate multipliers, then adds 600 BTU/hr per occupant. 12000 BTU/hr = 1 ton.

**Acceptance criteria:**
- `compute_cooling_load(5, 4, 3, "average", "hot", 2)` returns a dict with positive `btu_per_hour` and `recommended_tons`
- Invalid insulation or climate raises ValueError
- Zero or negative dimensions raise ValueError
- Each acceptance criterion has at least one unit test
- All tests pass

---

## TASK: Wire calc to CLI with JSON output, write README

**State:** [DONE]

**Result:**
- Branch: feature/cli-readme
- Files: hvac/__main__.py (rewritten), tests/test_cli.py, tests/test_readme.py, README.md
- Tests: 25 total, all passing

**Description:**
Update `hvac/__main__.py` so `python -m hvac calc --length 5 --width 4 --height 3 --insulation average --climate hot --occupants 2` prints a human-readable summary; with `--json`, prints the dict as JSON to stdout. Then write a README with install, usage, and 3 example invocations.

**Acceptance criteria:**
- Argparse validates required args and `--insulation`/`--climate` choices (invalid → exit 2)
- Plain mode prints "Cooling load: NNNN BTU/hr — recommended X.X tons"
- `--json` flag outputs valid JSON only (no human prose)
- README has Install, Usage, Examples sections
- Integration test (subprocess) checks both plain and JSON modes
- A test grep-asserts the README references the `calc` subcommand
