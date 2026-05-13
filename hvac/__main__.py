"""Command-line entry point for the hvac package."""
from __future__ import annotations

import argparse
import json
import sys

from hvac import __version__
from hvac.calc import (
    CLIMATE_FACTORS,
    INSULATION_FACTORS,
    compute_cooling_load,
)


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="hvac",
        description=f"hvac {__version__} — HVAC engineering helpers",
    )
    sub = p.add_subparsers(dest="command")

    calc = sub.add_parser("calc", help="Estimate cooling load for a room")
    calc.add_argument("--length", type=float, required=True, help="Room length in metres")
    calc.add_argument("--width", type=float, required=True, help="Room width in metres")
    calc.add_argument("--height", type=float, required=True, help="Room height in metres")
    calc.add_argument(
        "--insulation",
        choices=sorted(INSULATION_FACTORS),
        required=True,
        help="Insulation quality of the room",
    )
    calc.add_argument(
        "--climate",
        choices=sorted(CLIMATE_FACTORS),
        required=True,
        help="Climate zone the building is in",
    )
    calc.add_argument(
        "--occupants",
        type=int,
        default=0,
        help="Number of people typically in the room (default 0)",
    )
    calc.add_argument(
        "--json",
        dest="as_json",
        action="store_true",
        help="Print the result as JSON (only the JSON object, no human prose)",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command != "calc":
        print(f"hvac {__version__} — HVAC engineering helpers")
        print("Run `python -m hvac calc --help` to estimate a cooling load.")
        return 0

    try:
        result = compute_cooling_load(
            args.length, args.width, args.height,
            args.insulation, args.climate, args.occupants,
        )
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    if args.as_json:
        print(json.dumps(result))
    else:
        btu = result["btu_per_hour"]
        tons = result["recommended_tons"]
        print(f"Cooling load: {btu:,.0f} BTU/hr — recommended {tons:.2f} tons")
    return 0


if __name__ == "__main__":
    sys.exit(main())
