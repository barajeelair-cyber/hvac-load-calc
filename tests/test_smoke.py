import subprocess
import sys

import hvac


def test_version_is_set() -> None:
    assert hvac.__version__
    assert isinstance(hvac.__version__, str)


def test_module_runs_and_prints_banner() -> None:
    out = subprocess.check_output([sys.executable, "-m", "hvac"], text=True)
    assert "hvac" in out.lower()
    assert hvac.__version__ in out
