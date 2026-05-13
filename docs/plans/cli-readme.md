# Plan: cli-readme
1. Update `hvac/__main__.py` with argparse: top-level + `calc` subcommand with all flags
2. Default mode prints human summary; `--json` prints JSON
3. Add `tests/test_cli.py` covering plain mode, JSON mode, exit-2 on bad enum
4. Write README.md
5. Add `tests/test_readme.py` for grep-assertion
6. pytest

## Done when
- [ ] All new tests pass
- [ ] All earlier tests still pass
