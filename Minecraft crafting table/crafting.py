from inventory import Inventory
from recipes import crafting_recipes

def craft_item(inventory, item_to_craft):
    if item_to_craft in crafting_recipes:
        recipe = crafting_recipes[item_to_craft]
        required_items = recipe["input"]
        output_item = recipe["output"]

        can_craft = True
        for item, quantity in required_items.items():
            if not inventory.has_item(item, quantity):
                can_craft = False
                print(f"You don't have enough {item} to craft {item_to_craft}.")
                break

        if can_craft:
            for item, quantity in required_items.items():
                inventory.remove_item(item, quantity)
            for item, quantity in output_item.items():
                inventory.add_item(item, quantity)
            print(f"You crafted {item_to_craft}!")
    else:
        print("That's not a valid crafting recipe.")