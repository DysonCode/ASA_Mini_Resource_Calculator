from Core.calculator import CraftingEngine


def menu() -> None:
    engine = CraftingEngine()

    while True:
        print("\nASA Resource Calculator")
        for recipe_id, data in engine.recipes.items():
            print(f" - {data['display_name']} ({recipe_id})")

        station = input("\nStation (m = Mortar & Pestle, c = Chemistry): ").strip()
        print("1. Target Calculation (Raw Materials & Tree)")
        print("2. Yield Calculation (Max Output from Inventory)")
        print("3. Exit")

        choice = input("\nSelect (1-3): ").strip()
        if choice == "3":
            break

        try:
            name = input("What to craft?: ")
            if choice == "1":
                amount = int(input("How much to craft?: "))
                result = engine.calculate_raw_materials(name, amount, station)
                print(f"\nRaw Materials for {result['target_amount']}x {result['display_name']}:")
                for mat, qty in result["raw_materials"].items():
                    print(f" - {mat}: {qty}")

            elif choice == "2":
                recipe_id = engine.resolve_recipe_id(name)
                inventory = {
                    ing: int(input(f"How much {ing} do you have?: "))
                    for ing in engine.recipes[recipe_id]["ingredients"]
                }
                result = engine.calculate_max_yield(name, inventory, station)
                print(f"\nMax Yield: {result['max_yield']} ({result['crafting_cycles']} cycles)")
                print(f"Leftover Resources: {result['resources_left']}")
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    menu()