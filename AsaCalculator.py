RECIPES = {
    "sparkpowder": {
        "ingredients": {"flint": 2, "stone": 1},
        "yield": 2
    },
    "gunpowder": {
        "ingredients": {"sparkpowder": 1, "charcoal": 1},
        "yield": 1
    },
    "narcotics": {
        "ingredients": {"narcoberries": 5, "spoiled meat": 1},
        "yield": 1
    },
    "stimulant": {
        "ingredients": {"stimberries": 5, "sparkpowder": 2},
        "yield": 1
    },
    "cementing paste": {
        "ingredients": {"chitin": 4, "stone": 8},
        "yield": 1
    }
}
# Scaling for crafting stations

# Mortar & Pestle
#   ingredient_modifier = 1
#   yield_modifier = 1

# Chemistry Station
#   ingredient_modifier = 4
#   yield_modifier = 6

def get_station():
    while True:
        station = input("Mortar & Pestle or Chemistry Station? (m or c): ").strip().lower()
        if station in {"m", "c"}:
            return station
        print("Invalid input. Please enter 'm' or 'c'.")

def calculate_raw_materials(recipe_name, target_amount, station):
    recipe = RECIPES.get(recipe_name)
    if not recipe:
        print("Recipe not found.")
        return
    if station == "m":
        ingredient_modifier = 1
        yield_modifier = 1
    elif station == "c":
        ingredient_modifier = 4
        yield_modifier = 6
    else:
        print("Invalid station input.")
        return
    print(f"Calculating raw materials for {recipe_name} (Target: {target_amount})")
    for ingredient, required_amount in recipe["ingredients"].items():
        print(f"- {ingredient}: {(required_amount * ingredient_modifier) * target_amount // (recipe['yield'] * yield_modifier)}")

def calculate_max_yield(recipe_name, available_resources, station):
    recipe = RECIPES.get(recipe_name)
    if not recipe:
        print("Recipe not found.")
        return
    if station == "m":
        ingredient_modifier = 1
        yield_modifier = 1
    elif station == "c":
        ingredient_modifier = 4
        yield_modifier = 6
    else:
        print("Invalid station input.")
        return
    possible_craft_amount = []
    for ingredient, required_amount in recipe ["ingredients"].items():
        if ingredient in available_resources:
            possible_craft_amount.append(available_resources[ingredient] // (required_amount * ingredient_modifier))
    if possible_craft_amount:
        crafting_cycles = min(possible_craft_amount)
        max_yield = crafting_cycles * (recipe["yield"] * yield_modifier) 
        resources_left = {ingredient: available_resources[ingredient] - (crafting_cycles * (required_amount * ingredient_modifier)) for ingredient, required_amount in recipe["ingredients"].items()}
        print(f"\nMaximum yield for {recipe_name}: {max_yield}")
        print(f"Amount of crafts possible: {crafting_cycles}")
        print(f"Resources left after crafting: {resources_left}")
    else:
        print(f"Not enough resources to craft any units of {recipe_name}.")

def menu():
    while True:
        print("\n ASA Resource Calculator")
        print("    - Recipe Options -")
        for recipe in RECIPES:
            print(f" - {recipe}")
        station = get_station()
        print("1. Target Calculation") # given target item + amount, calculate amount of resources
        print("2. Yield Calculation") # given amount of resource calculate max yield of item
        print("3. Exit")

        choice = input("\n Select (1-3): ").strip()

        if choice == "1":
            recipe_name = input("What to craft?: ").strip().lower()
            target_amount = int(input("How much to craft?: "))
            calculate_raw_materials(recipe_name, target_amount, station)
        
        elif choice == "2":
            recipe_name = input("What to craft?: ").strip().lower()
            available_resources = {ingredient: int(input(f"How much {ingredient} do you have?: ")) for ingredient in RECIPES[recipe_name]["ingredients"]}
            calculate_max_yield(recipe_name, available_resources, station)

        elif choice == "3":
            print("Exiting")
            break

        else:
            print("Invalid input.")

if __name__ == "__main__":
    menu()