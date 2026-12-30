import pytest
from Core.calculator import CraftingEngine


@pytest.fixture
def engine() -> CraftingEngine:
    return CraftingEngine()


def test_multi_tier_gunpowder_mortar(engine: CraftingEngine) -> None:
    # 1 Gunpowder needs 1 Sparkpowder (yields 2 -> needs 2 Flint, 1 Stone) + 1 Charcoal
    result = engine.calculate_raw_materials("gp", 1, "m")
    assert result["raw_materials"] == {"flint": 2, "stone": 1, "charcoal": 1}


def test_chemistry_station_rounds_up_partial_batch(engine: CraftingEngine) -> None:
    # Chemistry bench yields 6 Sparkpowder per cycle (cost: 8 Flint, 4 Stone)
    result = engine.calculate_raw_materials("sparkpowder", 1, "c")
    assert result["dependency_tree"]["cycles"] == 1
    assert result["raw_materials"] == {"flint": 8, "stone": 4}


def test_case_insensitive_recipe_lookup(engine: CraftingEngine) -> None:
    result = engine.calculate_raw_materials("bug repellent", 1, "m")
    assert result["target_item"] == "bug repellent"
    assert result["raw_materials"]["narcoberries"] == 10


def test_max_yield_handles_missing_ingredient(engine: CraftingEngine) -> None:
    # Passing Flint without Stone should yield 0 instead of ignoring Stone
    result = engine.calculate_max_yield("sparkpowder", {"flint": 50}, "m")
    assert result["max_yield"] == 0


def test_invalid_recipe_raises_value_error(engine: CraftingEngine) -> None:
    with pytest.raises(ValueError):
        engine.calculate_raw_materials("tek_rifle", 1, "m")