import random
import time

def display_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * (len(row) * 4 - 1))

def create_empty_board(size):
    return [[" " for _ in range(size)] for _ in range(size)]

def place_mine(board, num_mines):
    size = len(board)
    mines_placed = 0
    while mines_placed < num_mines:
        row = random.randint(0, size - 1)
        col = random.randint(0, size - 1)
        if board[row][col] != "M":
            board[row][col] = "M"
            mines_placed += 1

def is_valid(row, col, size):
    return 0 <= row < size and 0 <= col < size

def count_neighboring_mines(board, row, col):
    size = len(board)
    count = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            if (i != 0 or j != 0) and is_valid(row + i, col + j, size):
                if board[row + i][col + j] == "M":
                    count += 1
    return count

def reveal_cell(board, visible_board, row, col):
    size = len(board)
    if not is_valid(row, col, size) or visible_board[row][col] != " ":
        return

    if board[row][col] == "M":
        visible_board[row][col] = "X" # Mark as exploded mine
        return False # Game over

    num_mines = count_neighboring_mines(board, row, col)
    visible_board[row][col] = str(num_mines)

    if num_mines == 0:
        for i in range(-1, 2):
            for j in range(-1, 2):
                reveal_cell(board, visible_board, row + i, col + j)

    return True # Game continues

def handle_structure_encounter(inventory, hearts, time_of_day, structure):
    """Handles encounters with different structures."""
    print(f"You encountered a {structure}!")
    # Add specific logic for each structure here
    if structure == "village":
        print("You found a friendly village! You can trade here.")
        # Example: Add a basic trading option or rest
    elif structure == "cave_entrance":
        print("You found a dark cave entrance. Do you dare to enter?")
        # Example: Option to explore the cave (leads to a mini-game or encounter)
    elif structure == "dungeon_entrance":
        print("A chilling aura emanates from the dungeon entrance. Prepare for a challenge!")
        # Example: Option to enter the dungeon (leads to a combat encounter)

def handle_encounter(inventory, hearts, time_of_day, area, game_mode):
    """Handles encounters in different areas, including specific mob fights."""
    if area == "Mountains" and random.random() < 0.3 and "Ancient Sword" not in inventory: # 30% chance to find the sword in the mountains
        print("You found an Ancient Sword! But a Swordszomb is guarding it!")
        swordszomb_health = 10
        while swordszomb_health > 0 and hearts > 0:
            print(f"Swordszomb Health: {swordszomb_health}, Your Hearts: {hearts}")
            fight_action = input("What do you do? (fight, run): ").lower()
            if fight_action == "fight":
                print("You attack the Swordszomb!")
                swordszomb_health -= 5
                if swordszomb_health > 0:
                    print("The Swordszomb attacks you!")
                    hearts -= 4
            elif fight_action == "run":
                print("You attempt to run away.")
                if random.random() < 0.5: # 50% chance to escape
                    print("You successfully escaped!")
                    return hearts # Return current hearts, encounter ends
                else:
                    print("You failed to escape!")
                    print("The Swordszomb attacks you!")
                    hearts -= 4
            else:
                print("Invalid action.")
        if swordszomb_health <= 0:
            print("You defeated the Swordszomb and claimed the Ancient Sword!")
            inventory.append("Ancient Sword")
            return hearts # Return current hearts, encounter ends
        elif hearts <= 0 and game_mode == "survival":
            return 0 # Player died
    """Handles random encounters in different areas."""
    print(f"You encountered something in the {area}!")
    # Basic encounter logic (can be expanded later)
    if game_mode == "survival":
        if area == "Forest":
            encounter_type = random.choice(["zombie", "skeleton", "wolf"])
            if encounter_type == "zombie":
                print("A zombie shambles towards you!")
                # Add combat or evasion logic that affects hearts
            elif encounter_type == "skeleton":
                print("A skeleton raises its bow!")
                # Add combat or evasion logic that affects hearts
            elif encounter_type == "wolf":
                print("A wild wolf eyes you hungrily!")
                # Add combat or evasion logic that affects hearts
        # Add encounters for other areas that affect hearts
        # For now, let's just reduce hearts by 1 for any survival encounter
        print("You lost 1 heart in the encounter.")
        return hearts - 1
    else: # Creative mode
        print("You easily fend off the creatures in Creative mode.")
        return hearts # Hearts are not affected in Creative mode

def minecraft_game():
    """Main game loop for the Minimalist Minecraft game."""
    inventory = []  # Player's inventory
    hearts = 5  # Player's health
    time_of_day = "day"  # Can be "day" or "night"
    current_area = "Plains"  # Starting area
    mythic_items_found = []  # List to track found mythic items
    ender_block_found = False # Flag to ensure Ender Block is found only once
    print("Welcome to Minimalist Minecraft!")
    print("You're a trapped soul in this world. Find a way to escape. You have 72 hours.")

    while True:
        game_mode_input = input("Choose game mode (survival/creative): ").lower()
        if game_mode_input in ["survival", "creative"]:
            game_mode = game_mode_input
            break
        else:
            print("Invalid game mode. Please choose survival or creative.")
    print(f"You are playing in {game_mode} mode.")
    print("You are in the Plains.")

    areas = ["Plains", "Forest", "Mountains", "Desert"] # Available areas

    while hearts > 0 or game_mode == "creative":
        # Check for win condition
        if "Mythic Book" in inventory and "Mythic Sword" in inventory and "Ender Block" in inventory:
            print("A portal shimmers into existence... you found a way back!")
            break # End the game

        print(f"Current Area: {current_area}")
        if game_mode == "survival":
            print(f"Hearts: {hearts}")
        print(f"Time: {time_of_day}")
        if game_mode == "survival":
            print(f"Inventory: {inventory}")

        action = input("What do you want to do? (explore, inventory, rest, quit): ").lower()

        if action == "explore":
            print("You start exploring the area...")
            time.sleep(2) # Simulate exploration time

            # Initialize discovery_type
            discovery_type = None

            # Chance to find a mythic item
            if random.random() < 0.1: # 10% chance of finding a mythic item
                possible_mythic_items = []
                if "Mythic Book" not in inventory:
                    possible_mythic_items.append("Mythic Book")
                if "Mythic Sword" not in inventory:
                    possible_mythic_items.append("Mythic Sword")
                if "Ender Block" not in inventory and not ender_block_found:
                    possible_mythic_items.append("Ender Block")

                if possible_mythic_items:
                    found_item = random.choice(possible_mythic_items)
                    inventory.append(found_item)
                    print(f"You found a {found_item}!")
                    if found_item == "Ender Block":
                        ender_block_found = True # Set the flag
            else: # Standard exploration
                discovery_chance = random.random() # Chance of finding something
                discovery_type = "nothing" # Default to nothing if no significant discovery initially

                if discovery_chance < 0.6: # 60% chance of a discovery
                    discovery_type = random.choice(["area", "structure", "nothing"])

                    if discovery_type == "area":
                        possible_new_areas = [area for area in areas if area != current_area]
                        if possible_new_areas:
                            new_area = random.choice(possible_new_areas)
                            print(f"You discovered a new area: {new_area}!")
                            # Handle encounter immediately when entering a new area with potential dangers
                            if new_area == "Forest":
                                hearts = handle_encounter(inventory, hearts, time_of_day, new_area, game_mode)

                            current_area = new_area
                        else:
                            print("You explored the area and didn\'t find any new areas.")

                    if discovery_type != "area" and random.random() < 0.4: # 40% chance of finding a structure if no area found or if area was found but no structure in that area
                        discovery_type = "structure" # Assign structure type
                        structure = random.choice(["village", "cave_entrance", "dungeon_entrance"]) # Add more structures later
                        print(f"You found a {structure.replace('_', ' ')}!")
                        handle_structure_encounter(inventory, hearts, time_of_day, structure)  # Placeholder for structure encounters
                else: # 60% chance of finding nothing if no area found
                    print("You explored the area but found nothing interesting.")
        elif action == "inventory":
            if game_mode == "survival":
                if inventory:
                    print("Your Inventory:")
                    for item in inventory:
                        print(f"- {item}")
                else:
                    print("Your inventory is empty.")
            else:
                print("Inventory is not available in Creative mode.")

        elif action == "rest":
            print("You find a safe spot to rest.")
            if game_mode == "survival":
                hearts = min(5, hearts + 1) # Restore 1 heart, not exceeding max hearts
                print("You feel refreshed.")
            time_of_day = "day" # Resting makes it day
            time.sleep(2)

        elif action == "quit":
            print("Thanks for playing!")
            break
        else:
            print("Invalid action.")
    if hearts <= 0 and game_mode == "survival":
        print("Game Over!")

if __name__ == "__main__":
    minecraft_game()
