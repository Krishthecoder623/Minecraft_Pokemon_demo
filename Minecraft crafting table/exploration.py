import random

def explore(inventory):
    print("You are exploring the forest...")
    found_items = {}

    # Simulate finding different resources in a forest
    if random.random() < 0.8: # 80% chance to find wood
        quantity = random.randint(1, 5)
        found_items["wood"] = quantity
        inventory.add_item("wood", quantity)

    if random.random() < 0.6: # 60% chance to find leaves (can be broken down later)
        quantity = random.randint(1, 7)
        found_items["leaves"] = quantity
        inventory.add_item("leaves", quantity)

    if random.random() < 0.4: # 40% chance to find dirt
        quantity = random.randint(1, 6)
        found_items["dirt"] = quantity
        inventory.add_item("dirt", quantity)

    if random.random() < 0.3: # 30% chance to find seeds (for farming later)
        quantity = random.randint(1, 3)
        found_items["seeds"] = quantity
        inventory.add_item("seeds", quantity)

    if random.random() < 0.1: # 10% chance to find an apple
        quantity = random.randint(1, 2)
        found_items["apple"] = quantity
        inventory.add_item("apple", quantity)

    if not found_items:
        print("You didn't find anything interesting this time.")
    else:
        print("You found:")
        for item, quantity in found_items.items():
            print(f"- {item}: {quantity}")