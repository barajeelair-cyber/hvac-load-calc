"""Cooling-load estimator.

Deliberately simple model — volume × base × modifiers + occupant heat gain.
Used as a placeholder for a real heat-load calculation (Manual J etc.).
"""
from __future__ import annotations

import math
from typing import Final

INSULATION_FACTORS: Final[dict[str, float]] = {
    "poor": 1.20,
    "average": 1.00,
    "good": 0.85,
}
CLIMATE_FACTORS: Final[dict[str, float]] = {
    "temperate": 0.85,
    "hot": 1.00,
    "very_hot": 1.20,
}
BASE_BTU_PER_M3: Final[float] = 700.0
OCCUPANT_BTU: Final[float] = 600.0
BTU_PER_TON: Final[float] = 12000.0


def _round_up_quarter(x: float) -> float:
    """Round UP to the nearest 0.25 (typical AC unit sizing increment)."""
    return math.ceil(x * 4) / 4


def compute_cooling_load(
    length_m: float,
    width_m: float,
    height_m: float,
    insulation: str,
    climate: str,
    occupants: int,
) -> dict[str, float]:
    """Estimate cooling load for a single room.

    Returns a dict with btu_per_hour (float) and recommended_tons (float,
    rounded up to nearest 0.25 ton).

    Raises ValueError for any out-of-range input.
    """
    for name, value in (("length_m", length_m), ("width_m", width_m), ("height_m", height_m)):
        if value <= 0:
            raise ValueError(f"{name} must be positive, got {value!r}")
    if occupants < 0:
        raise ValueError(f"occupants must be >= 0, got {occupants!r}")

    if insulation not in INSULATION_FACTORS:
        raise ValueError(
            f"insulation must be one of {sorted(INSULATION_FACTORS)}, got {insulation!r}"
        )
    if climate not in CLIMATE_FACTORS:
        raise ValueError(
            f"climate must be one of {sorted(CLIMATE_FACTORS)}, got {climate!r}"
        )

    volume = length_m * width_m * height_m
    base = volume * BASE_BTU_PER_M3
    btu = base * INSULATION_FACTORS[insulation] * CLIMATE_FACTORS[climate]
    btu += occupants * OCCUPANT_BTU
    tons = _round_up_quarter(btu / BTU_PER_TON)
    return {"btu_per_hour": round(btu, 2), "recommended_tons": tons}
