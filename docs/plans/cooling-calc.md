# Plan: cooling-calc
1. Create `hvac/calc.py` with INSULATION_FACTORS, CLIMATE_FACTORS dicts and compute_cooling_load
2. Validate inputs: raise ValueError with clear messages
3. Compute as per spec; recommend_tons rounded UP to nearest 0.25
4. Add `tests/test_calc.py` covering: happy path, each insulation level, each climate level, zero occupants, invalid insulation, invalid climate, negative dimensions, negative occupants
5. Run pytest

## Done when
- [ ] All 9+ test cases pass
