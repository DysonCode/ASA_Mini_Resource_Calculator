import json
import math
from pathlib import Path
from typing import Any

DEFAULT_DATA_PATH = Path(__file__).parent / "recipes.json"


class CraftingEngine:
    def __init__(self, data_path: Path = DEFAULT_DATA_PATH) -> None:
        with open(data_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        self.stations: dict[str, Any] = data["stations"]
        self.recipes: dict[str, Any] = data["recipes"]
        self.aliases: dict[str, str] = data["aliases"]

    def resolve_recipe_id(self, name: str) -> str:
        normalized = name.strip().lower()
        recipe_id = self.aliases.get(normalized, normalized)
        if recipe_id not in self.recipes:
            raise ValueError(f"Unknown recipe: '{name}'")
        return recipe_id

    def resolve_station(self, station_input: str) -> tuple[str, dict[str, Any]]:
        normalized = station_input.strip().lower()
        if normalized in self.stations:
            return normalized, self.stations[normalized]
        for station_id, config in self.stations.items():
            if config.get("alias") == normalized:
                return station_id, config
        raise ValueError(f"Unknown station: '{station_input}'")

    def calculate_raw_materials(
        self, recipe_name: str, target_amount: int, station: str
    ) -> dict[str, Any]:
        if target_amount <= 0:
            raise ValueError("Target amount must be greater than zero.")

        recipe_id = self.resolve_recipe_id(recipe_name)
        station_id, station_cfg = self.resolve_station(station)

        raw_totals: dict[str, int] = {}

        def build_tree(item_id: str, needed_qty: int) -> dict[str, Any]:
            if item_id not in self.recipes:
                raw_totals[item_id] = raw_totals.get(item_id, 0) + needed_qty
                return {
                    "item_id": item_id,
                    "display_name": item_id.title(),
                    "needed": needed_qty,
                    "is_raw": True,
                    "children": [],
                }

            recipe = self.recipes[item_id]
            ing_mod = station_cfg["ingredient_modifier"]
            yield_mod = station_cfg["yield_modifier"]

            effective_yield = recipe["yield"] * yield_mod
            cycles = math.ceil(needed_qty / effective_yield)
            crafted_qty = cycles * effective_yield

            children = []
            for sub_item, base_req in recipe["ingredients"].items():
                sub_needed = cycles * base_req * ing_mod
                children.append(build_tree(sub_item, sub_needed))

            return {
                "item_id": item_id,
                "display_name": recipe["display_name"],
                "needed": needed_qty,
                "crafted": crafted_qty,
                "cycles": cycles,
                "is_raw": False,
                "children": children,
            }

        dependency_tree = build_tree(recipe_id, target_amount)

        return {
            "target_item": recipe_id,
            "display_name": self.recipes[recipe_id]["display_name"],
            "target_amount": target_amount,
            "station": station_id,
            "raw_materials": raw_totals,
            "dependency_tree": dependency_tree,
        }

    def calculate_max_yield(
        self, recipe_name: str, available_resources: dict[str, int], station: str
    ) -> dict[str, Any]:
        recipe_id = self.resolve_recipe_id(recipe_name)
        station_id, station_cfg = self.resolve_station(station)
        recipe = self.recipes[recipe_id]

        ing_mod = station_cfg["ingredient_modifier"]
        yield_mod = station_cfg["yield_modifier"]

        normalized_inventory = {
            k.strip().lower(): max(0, v) for k, v in available_resources.items()
        }

        possible_cycles = []
        for ingredient, base_req in recipe["ingredients"].items():
            cost_per_cycle = base_req * ing_mod
            have = normalized_inventory.get(ingredient, 0)
            possible_cycles.append(have // cost_per_cycle)

        cycles = min(possible_cycles) if possible_cycles else 0
        max_yield = cycles * recipe["yield"] * yield_mod

        resources_left = {
            ingredient: normalized_inventory.get(ingredient, 0)
            - (cycles * base_req * ing_mod)
            for ingredient, base_req in recipe["ingredients"].items()
        }

        return {
            "target_item": recipe_id,
            "display_name": recipe["display_name"],
            "station": station_id,
            "crafting_cycles": cycles,
            "max_yield": max_yield,
            "resources_left": resources_left,
        }