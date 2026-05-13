# Plan: pkg-scaffold
1. Create `requirements.txt` with pytest only
2. Create `hvac/__init__.py` exposing `__version__`
3. Create `hvac/__main__.py` printing banner
4. Create `tests/__init__.py` (empty)
5. Create `tests/test_smoke.py` covering import + version + banner via subprocess
6. Run pytest

## Done when
- [ ] pytest shows 1+ passing test
- [ ] `python -m hvac` prints banner
