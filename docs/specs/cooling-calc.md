# Spec: Cooling load calculator

## Problem
Need a pure function to estimate cooling load for a room. Plain physics-lite — volume × base factor × modifiers + occupant heat gain.

## Acceptance criteria
- Function signature: `compute_cooling_load(length_m: float, width_m: float, height_m: float, insulation: str, climate: str, occupants: int) -> dict`
- Returns dict with keys `btu_per_hour` (float, > 0) and `recommended_tons` (float, > 0). 12000 BTU/hr = 1 ton.
- `insulation` in `{"poor","average","good"}`; otherwise ValueError
- `climate` in `{"temperate","hot","very_hot"}`; otherwise ValueError
- Any non-positive dimension → ValueError
- Negative occupants → ValueError; zero occupants OK
- Each criterion has at least one unit test

## Formula (deliberately simple — placeholder for a real heat load model)
- volume_m3 = length × width × height
- base = volume_m3 × 700 BTU/hr-per-m³
- insulation factor: poor 1.20, average 1.00, good 0.85
- climate factor: temperate 0.85, hot 1.00, very_hot 1.20
- occupant_load = occupants × 600
- btu_per_hour = base × insulation_factor × climate_factor + occupant_load
- recommended_tons = btu_per_hour / 12000 (rounded up to nearest 0.25)

## Out of scope
- CLI integration (next task)
