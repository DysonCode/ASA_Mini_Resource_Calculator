RECIPES = {
    "sparkpowder": {
        "ingredients": {"flint": 2, "stone": 1},
        "yield": 2
    },
    "gunpowder": {
        "ingredients": {"sparkpowder": 1, "charcoal": 1},
        "yield": 1
    }
}

def calculate_raw_materials(recipe_name, target_amount):
    recipe = RECIPES.get(recipe_name)
    if not recipe:
        print("Recipe not found.")
        return

    print(f"Calculating raw materials for {recipe_name} (Target: {target_amount})")
    for ingredient, required_amount in recipe["ingredients"].items():
        print(f"- {ingredient}: {required_amount * target_amount // recipe['yield']}")

def calculate_max_yield(recipe_name, available_resources):
    
    pass
def menu():
    while True:
        print("\n ASA Resource Calculator")
        print("1. Target Calculation") # given target item + amount, calculate amount of resources
        print("2. Yield Calculation") # given amount of resource calculate max yield of item
        print("3. Exit")

        choice = input("\n Select (1-3): ").strip()

        if choice == "1":
            recipe_name = input("What to craft? (sparkpoweder/gunpowder): ").strip().lower()
            target_amount = int(input("How much to craft?: "))
            print("test1")
            calculate_raw_materials(recipe_name, target_amount)
        
        elif choice == "2":
            print("test2")


        elif choice == "3":
            print("Exiting")
            break

        else:
            print("invalid input")

if __name__ == "__main__":
    menu()