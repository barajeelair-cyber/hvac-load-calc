import pytest

from hvac.calc import compute_cooling_load


def test_happy_path_returns_positive_values() -> None:
    r = compute_cooling_load(5, 4, 3, "average", "hot", 2)
    assert r["btu_per_hour"] > 0
    assert r["recommended_tons"] > 0


def test_btu_matches_formula_exactly() -> None:
    # 5x4x3 = 60 m^3; base = 60*700 = 42000
    # avg/hot factors are 1.00 -> 42000; +2 occupants*600 = +1200 -> 43200
    r = compute_cooling_load(5, 4, 3, "average", "hot", 2)
    assert r["btu_per_hour"] == 43200.0


def test_recommended_tons_rounds_up_quarter() -> None:
    # 43200 / 12000 = 3.6 -> rounded up to 3.75
    r = compute_cooling_load(5, 4, 3, "average", "hot", 2)
    assert r["recommended_tons"] == 3.75


@pytest.mark.parametrize("insulation,expected_factor", [("poor", 1.20), ("average", 1.00), ("good", 0.85)])
def test_each_insulation_level(insulation: str, expected_factor: float) -> None:
    r = compute_cooling_load(5, 4, 3, insulation, "hot", 0)
    expected = 60 * 700 * expected_factor
    assert r["btu_per_hour"] == round(expected, 2)


@pytest.mark.parametrize("climate,expected_factor", [("temperate", 0.85), ("hot", 1.00), ("very_hot", 1.20)])
def test_each_climate_level(climate: str, expected_factor: float) -> None:
    r = compute_cooling_load(5, 4, 3, "average", climate, 0)
    expected = 60 * 700 * expected_factor
    assert r["btu_per_hour"] == round(expected, 2)


def test_zero_occupants_ok() -> None:
    r = compute_cooling_load(3, 3, 3, "good", "temperate", 0)
    assert r["btu_per_hour"] > 0


def test_invalid_insulation_raises() -> None:
    with pytest.raises(ValueError, match="insulation"):
        compute_cooling_load(3, 3, 3, "perfect", "hot", 1)


def test_invalid_climate_raises() -> None:
    with pytest.raises(ValueError, match="climate"):
        compute_cooling_load(3, 3, 3, "average", "arctic", 1)


@pytest.mark.parametrize("bad_dim", [0, -1, -0.5])
def test_non_positive_dimension_raises(bad_dim: float) -> None:
    with pytest.raises(ValueError):
        compute_cooling_load(bad_dim, 3, 3, "average", "hot", 1)


def test_negative_occupants_raises() -> None:
    with pytest.raises(ValueError, match="occupants"):
        compute_cooling_load(3, 3, 3, "average", "hot", -1)
