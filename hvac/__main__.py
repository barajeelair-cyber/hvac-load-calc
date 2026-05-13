"""Module entry point.

Running `python -m hvac` from a shell hits this file. Later tasks will turn
this into an argparse-driven CLI; for now it just prints a banner.
"""
from hvac import __version__


def main() -> None:
    print(f"hvac {__version__} — HVAC engineering helpers")


if __name__ == "__main__":
    main()
