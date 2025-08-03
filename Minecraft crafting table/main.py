from inventory import Inventory
from crafting import craft_item
from exploration import explore
from recipes import crafting_recipes # Import crafting_recipes to display them

def main():
    player_inventory = Inventory()

    print("Welcome to the Text-Based Minecraft Crafting Bench Simulator!")

    while True:
        player_inventory.display_inventory()

        action = input("What would you like to do? (craft, explore, recipes, quit): ").lower()

        if action == "craft":
            item_to_craft = input("What item would you like to craft?: ").lower()
            craft_item(player_inventory, item_to_craft)
        elif action == "explore":
            explore(player_inventory)
        elif action == "recipes":
            print("Crafting Recipes:")
            for recipe, details in crafting_recipes.items():
                input_items = ", ".join([f"{qty} {item}" for item, qty in details['input'].items()])
                output_item = ", ".join([f"{qty} {item}" for item, qty in details['output'].items()])
                print(f"- {recipe}: {input_items} -> {output_item}")
        elif action == "quit":
            print("Thanks for playing!")
            break
        else:
            print("Invalid action. Please choose 'craft', 'explore', 'recipes', or 'quit'.")

if __name__ == "__main__":
    main()