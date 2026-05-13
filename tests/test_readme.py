"""Smoke test: README references the CLI subcommand."""
from pathlib import Path


def test_readme_mentions_calc_subcommand() -> None:
    readme = Path("README.md").read_text()
    assert "hvac calc" in readme
    assert "BTU/hr" in readme


def test_readme_has_required_sections() -> None:
    readme = Path("README.md").read_text()
    for section in ("## Install", "## Usage", "## Examples", "## Test"):
        assert section in readme
