import json
import subprocess
import sys


def _run(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "hvac", *args],
        text=True,
        capture_output=True,
    )


BASE_ARGS = [
    "calc",
    "--length", "5",
    "--width", "4",
    "--height", "3",
    "--insulation", "average",
    "--climate", "hot",
    "--occupants", "2",
]


def test_calc_plain_output() -> None:
    r = _run(BASE_ARGS)
    assert r.returncode == 0, r.stderr
    assert "BTU/hr" in r.stdout
    assert "tons" in r.stdout


def test_calc_json_output() -> None:
    r = _run([*BASE_ARGS, "--json"])
    assert r.returncode == 0, r.stderr
    payload = json.loads(r.stdout)
    assert payload["btu_per_hour"] == 43200.0
    assert payload["recommended_tons"] == 3.75


def test_invalid_insulation_exit_2() -> None:
    bad = list(BASE_ARGS)
    bad[bad.index("average")] = "perfect"
    r = _run(bad)
    assert r.returncode == 2


def test_invalid_climate_exit_2() -> None:
    bad = list(BASE_ARGS)
    bad[bad.index("hot")] = "arctic"
    r = _run(bad)
    assert r.returncode == 2


def test_no_subcommand_prints_help_banner() -> None:
    r = _run([])
    assert r.returncode == 0
    assert "hvac" in r.stdout.lower()
