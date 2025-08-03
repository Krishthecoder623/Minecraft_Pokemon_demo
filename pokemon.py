print('Script started')
import random
import time

# Define Pokemon data structure
pokemons = {
    "Pikachu": {
        "type": ["Electric"],
        "health": 80,
        "attack": 15,
        "weaknesses": ["Ground"],
        "strengths": ["Electric", "Flying", "Steel"],
        "complexity": {"ability": "Static", "description": "30% chance to paralyze the opponent on contact."}
    },
    "Charmander": {
        "type": ["Fire"],
        "health": 90,
        "attack": 20,
        "weaknesses": ["Water", "Ground", "Rock"],
        "strengths": ["Fire", "Grass", "Ice", "Bug", "Steel", "Fairy"],
        "complexity": {"ability": "Blaze", "description": "Fire attacks deal 50% more damage when health is below 30%."}
    },
    "Squirtle": {
        "type": ["Water"],
        "health": 95,
        "attack": 18,
        "weaknesses": ["Grass", "Electric"],
        "strengths": ["Water", "Fire", "Ice", "Steel"],
        "complexity": {"ability": "Torrent", "description": "Water attacks deal 50% more damage when health is below 30%."}
    },
    "Bulbasaur": {
        "type": ["Grass", "Poison"],
        "health": 100,
        "attack": 17,
        "weaknesses": ["Fire", "Ice", "Flying", "Psychic"],
        "strengths": ["Water", "Electric", "Grass", "Fighting", "Poison", "Bug", "Fairy"],
        "complexity": {"ability": "Overgrow", "description": "Grass attacks deal 50% more damage when health is below 30%."}
    },
    "Jigglypuff": {
        "type": ["Normal", "Fairy"],
        "health": 120,
        "attack": 10,
        "weaknesses": ["Poison", "Steel"],
        "strengths": ["Ghost", "Dragon"],
        "complexity": {"ability": "Cute Charm", "description": "30% chance to infatuate the opponent on contact."}
    },
    "Geodude": {
        "type": ["Rock", "Ground"],
        "health": 75,
        "attack": 22,
        "weaknesses": ["Water", "Grass", "Fighting", "Ground", "Steel", "Ice"],
        "strengths": ["Electric", "Poison", "Rock", "Fire", "Flying"],
        "complexity": {"ability": "Rock Head", "description": "Does not take recoil damage from attacks."}
    },
    "Zubat": {
        "type": ["Poison", "Flying"],
        "health": 70,
        "attack": 16,
        "weaknesses": ["Electric", "Ice", "Rock", "Psychic"],
        "strengths": ["Grass", "Fighting", "Poison", "Bug"],
        "complexity": {"ability": "Inner Focus", "description": "Cannot be made to flinch."}
    },
    "Machop": {
        "type": ["Fighting"],
        "health": 90,
        "attack": 25,
        "weaknesses": ["Flying", "Psychic", "Fairy"],
        "strengths": ["Bug", "Rock", "Dark"],
        "complexity": {"ability": "Guts", "description": "Attack is increased by 50% when afflicted by a status condition."}
    },
    "Gastly": {
        "type": ["Ghost", "Poison"],
        "health": 60,
        "attack": 19,
        "weaknesses": ["Ghost", "Psychic", "Ground"],
        "strengths": ["Normal", "Fighting", "Poison", "Bug"],
        "complexity": {"ability": "Levitate", "description": "Immune to Ground-type moves."}
    },
    "Magikarp": {
        "type": ["Water"],
        "health": 40,
        "attack": 5,
        "weaknesses": ["Grass", "Electric"],
        "strengths": ["Water", "Fire", "Ice", "Steel"],
        "complexity": {"ability": "Swift Swim", "description": "Speed is doubled during rain."} # Placeholder complexity
    }
    ,
    "Charizard": {
        "type": ["Fire", "Flying"],
        "health": 150,
        "attack": 35,
        "weaknesses": ["Rock", "Water", "Electric"],
        "strengths": ["Fire", "Grass", "Fighting", "Bug", "Steel", "Fairy"],
        "complexity": {"ability": "Blaze", "description": "Fire attacks deal 50% more damage when health is below 30%."}
    },
    "Blastoise": {
        "type": ["Water"],
        "health": 160,
        "attack": 30,
        "weaknesses": ["Grass", "Electric"],
        "strengths": ["Water", "Fire", "Ice", "Steel"],
        "complexity": {"ability": "Torrent", "description": "Water attacks deal 50% more damage when health is below 30%."}
    },
    "Venusaur": {
        "type": ["Grass", "Poison"],
        "health": 170,
        "attack": 28,
        "weaknesses": ["Fire", "Ice", "Flying", "Psychic"],
        "strengths": ["Water", "Electric", "Grass", "Fighting", "Poison", "Bug", "Fairy"],
        "complexity": {"ability": "Overgrow", "description": "Grass attacks deal 50% more damage when health is below 30%."}
    },
    "Alakazam": {
        "type": ["Psychic"],
        "health": 100,
        "attack": 40,
        "weaknesses": ["Bug", "Ghost", "Dark"],
        "strengths": ["Fighting", "Poison"],
        "complexity": {"ability": "Synchronize", "description": "If the opponent inflicts a status condition on this Pokemon, they also receive the same condition."}
    },
    "Gengar": {
        "type": ["Ghost", "Poison"],
        "health": 110,
        "attack": 38,
        "weaknesses": ["Ghost", "Psychic", "Ground"],
        "strengths": ["Normal", "Fighting", "Poison", "Bug"],
        "complexity": {"ability": "Cursed Body", "description": "30% chance of disabling the opponent's move for 4 turns when hit by an attack."}
    },
    "Arcanine": {
        "type": ["Fire"],
        "health": 140,
        "attack": 32,
        "weaknesses": ["Water", "Ground", "Rock"],
        "strengths": ["Fire", "Grass", "Ice", "Bug", "Steel", "Fairy"],
        "complexity": {"ability": "Intimidate", "description": "Lowers the opponent's Attack stat by one stage when entering battle."}
    },
    "Lapras": {
        "type": ["Water", "Ice"],
        "health": 180,
        "attack": 25,
        "weaknesses": ["Electric", "Grass", "Fighting", "Rock"],
        "strengths": ["Water", "Ice", "Fire", "Steel"],
        "complexity": {"ability": "Water Absorb", "description": "Heals 25% of max health when hit by a Water-type move."}
    },
    "Aerodactyl": {
        "type": ["Rock", "Flying"],
        "health": 130,
        "attack": 36,
        "weaknesses": ["Water", "Electric", "Ice", "Rock", "Steel"],
        "strengths": ["Normal", "Fighting", "Poison", "Bug", "Flying"],
        "complexity": {"ability": "Pressure", "description": "Raises the opponent's PP usage by one for each move they use."}
    },
    "Snorlax": {
        "type": ["Normal"],
        "health": 200,
        "attack": 20,
        "weaknesses": ["Fighting"],
        "strengths": ["Ghost"],
        "complexity": {"ability": "Thick Fat", "description": "Halves damage taken from Fire-type and Ice-type moves."}
    },
    "Dragonite": {
        "type": ["Dragon", "Flying"],
        "health": 190,
        "attack": 45,
        "weaknesses": ["Ice", "Rock", "Dragon", "Fairy"],
        "strengths": ["Fire", "Water", "Grass", "Fighting", "Bug", "Ground"],
        "complexity": {"ability": "Inner Focus", "description": "Cannot be made to flinch."}
    }
}

def get_pokemon_list(pokemon_dict):
    """Returns a list of Pokemon names."""
    return list(pokemon_dict.keys())

def select_pokemons(pokemon_list):
    """Handles the Pokemon selection process for two players (1-2-1 pick)."""
    player1_pokemons = []
    player2_pokemons = []
    available_pokemons = list(pokemon_list)

    def display_available():
        print("\nAvailable Pokemons:")
        for i, pokemon in enumerate(available_pokemons):
            print(f"{i + 1}. {pokemon}")

    def get_player_choice(player_name, num_to_pick, available_pokemons):
        choices = []
        for _ in range(num_to_pick):
            display_available()
            print(f"{player_name}, select Pokemon number {len(choices) + 1}:")
            while True:
                try:
                    choice = int(input(f"{player_name}, choose your Pokemon (enter number): ")) - 1
                    if 0 <= choice < len(available_pokemons):
                        # Create a copy of the pokemon data to avoid modifying the original dictionary
                        selected_pokemon = available_pokemons.pop(choice)
                        choices.append(selected_pokemon)
                        print(f"{player_name} selected {selected_pokemon}.")
                        break
                    else:
                        print("Invalid choice. Please enter a valid number.")
                except ValueError:
                    print("Invalid input. Please enter a number.")
        return choices

    # Player 1 picks first
    print("\\nPlayer 1's turn to pick 1 Pokemon.")
    player1_pokemons.extend(get_player_choice("Player 1", 1, available_pokemons))

    # Player 2 picks two
    print("\\nPlayer 2's turn to pick 2 Pokemon.")
    player2_pokemons.extend(get_player_choice("Player 2", 2, available_pokemons))
    # Player 1 picks two
    print("\\nPlayer 1's turn to pick 2 Pokemon.")
    player1_pokemons.extend(get_player_choice("Player 1", 2, available_pokemons))
 # Player 2 picks the last Pokemon
    print("\\nPlayer 2's turn to pick 1 Pokemon.")
    player2_pokemons.extend(get_player_choice("Player 2", 1, available_pokemons))
    

    return player1_pokemons, player2_pokemons

def calculate_damage(attacker_pokemon_data, defender_pokemon_data, attack_type):
    """Calculates damage based on elemental types, weaknesses, and strengths."""
    base_damage = attacker_pokemon_data["attack"]
    defender_types = defender_pokemon_data["type"]
    defender_weaknesses = defender_pokemon_data["weaknesses"]
    defender_strengths = defender_pokemon_data["strengths"]
    damage_multiplier = 1.0

    # Base multiplier, adjusted based on type effectiveness
    effectiveness_multiplier = 1.0

    if attack_type in defender_weaknesses:
        effectiveness_multiplier *= 2.0
        print("It's super effective!") # Narration for super effective
    elif any(strength in attacker_pokemon_data["type"] for strength in defender_strengths):
        damage_multiplier *= 0.5
        print("It's not very effective...")

    # Apply complexity effects that modify damage before calculation
    if attacker_pokemon_data["complexity"].get("ability") == "Blaze" and attacker_pokemon_data["health"] / attacker_pokemon_data["original_health"] < 0.3 and attack_type == "Fire":
        damage_multiplier *= 1.5
    if attacker_pokemon_data["complexity"].get("ability") == "Torrent" and attacker_pokemon_data["health"] / attacker_pokemon_data["original_health"] < 0.3 and attack_type == "Water":
        damage_multiplier *= 1.5

    return base_damage * effectiveness_multiplier


def pokemon_battle(player1_pokemons, player2_pokemons, pokemon_data):
    """Handles the Pokemon battle between two players."""
    # Initialize player current Pokemon indices and turn
    player1_current_pokemon_index = 0
    player2_current_pokemon_index = 0
    
    player1_powerup_used = False
    player2_powerup_used = False

    # Check if player teams are empty before starting the battle
    if not player1_pokemons or not player2_pokemons:
        print("Error: One or both players have no Pokemon!")
        return
    turn = 1  # 1 for Player 1, 2 for Player 2

    player1_pokemon_objects = []
    for name in player1_pokemons:
        pokemon_info = pokemon_data[name]
        player1_pokemon_objects.append({
            "name": name,
            "health": pokemon_info["health"],
            "attack": pokemon_info["attack"],
            "type": pokemon_info["type"],
            "weaknesses": pokemon_info["weaknesses"],
            "strengths": pokemon_info["strengths"],
            "complexity": pokemon_info["complexity"],
            "original_health": pokemon_info["health"] # Store original health for ability calculations
        })

    player2_pokemon_objects = []
    for name in player2_pokemons:
        pokemon_info = pokemon_data[name]
        player2_pokemon_objects.append({
            "name": name,
            "health": pokemon_info["health"],
            "attack": pokemon_info["attack"],
            "type": pokemon_info["type"],
            "weaknesses": pokemon_info["weaknesses"],
            "strengths": pokemon_info["strengths"],
            "complexity": pokemon_info["complexity"],
            "original_health": pokemon_info["health"] # Store original health for ability calculations
        })


    while any(p["health"] > 0 for p in player1_pokemon_objects) and any(p["health"] > 0 for p in player2_pokemon_objects):
        if turn == 1:
            print("\n--- Player 1's Turn ---")
            current_team = player1_pokemon_objects
            opponent_team = player2_pokemon_objects
            current_pokemon_index = player1_current_pokemon_index
            # Find the index of the opponent's active Pokemon
            opponent_pokemon_index = next((i for i, p in enumerate(player2_pokemon_objects) if p["health"] > 0), None)
            player_name = "Player 1"
        else:
            print("\n--- Player 2's Turn ---")
            current_team = player2_pokemon_objects
            opponent_team = player1_pokemon_objects
            current_pokemon_index = player2_current_pokemon_index # Index of Player 2's active Pokemon
            # Find the index of the opponent's active Pokemon
            opponent_pokemon_index = next((i for i, p in enumerate(player1_pokemon_objects) if p["health"] > 0), None)
            player_name = "Player 2"

        # Check if there are active Pokemon for both players
        if current_pokemon_index is None or opponent_pokemon_index is None:
            break # End battle if a player has no active Pokemon

        current_pokemon = current_team[current_pokemon_index]
        opponent_pokemon = opponent_team[opponent_pokemon_index]

        print(f"Active Pokemon: {current_pokemon['name']} (Health: {current_pokemon['health']:.2f}/{current_pokemon['original_health']})") # Fixed extra space
        print(f"Opponent's active Pokemon: {opponent_pokemon['name']} (Health: {opponent_pokemon['health']:.2f}/{opponent_pokemon['original_health']})")

        if turn == 1:  # Player 1's actions
            action = input("Choose action (attack, switch, use powerup): ").lower()
            if action == "attack":
                # Simple attack for now - could expand to different moves later
                # For simplicity, let's assume the first type listed is the attack type
                attack_type = current_pokemon["type"][0]
                damage = calculate_damage(current_pokemon, opponent_pokemon, attack_type)
                print(f"{current_pokemon['name']} used a {attack_type}-type attack!")
                opponent_pokemon["health"] -= damage
                print(f"{opponent_pokemon['name']} took {damage:.2f} damage.") # Format damage to 2 decimal places

                if opponent_pokemon["health"] <= 0:
                    print(f"{opponent_pokemon['name']} fainted!")
                    # Check for remaining Pokemon
                    if all(p["health"] <= 0 for p in opponent_team): # Indented to be part of the if block
                        print(f"Player 1 wins!") # Indented to be part of the if block
                        break # End battle
                    else:
                        # If the opponent's Pokemon fainted, the opponent needs to switch
                        if turn == 1: # If Player 1 attacked and opponent fainted, Player 2 switches
                            # Find the index of the next available Pokemon for Player 2
                            player2_current_pokemon_index = next((i for i, p in enumerate(player2_pokemon_objects) if p["health"] > 0), len(player2_pokemon_objects))
                            if player2_current_pokemon_index < len(player2_pokemon_objects):
                                print(f"Player 2 sends out {player2_pokemon_objects[player2_current_pokemon_index]['name']}!")

            elif action == "switch":
                living_pokemons = [(i, p) for i, p in enumerate(current_team) if p["health"] > 0]
                if len(living_pokemons) > 1: # Check if there are other living pokemons to switch to
                    print("Your available Pokemons to switch to:")
                    for i, pokemon in enumerate(living_pokemons):
                        print(f"{i+1}. {pokemon[1]['name']} (Health: {pokemon[1]['health']:.2f}/{pokemon[1]['original_health']})")
                    while True:
                        try:
                            switch_choice_index = int(input("Switch to which Pokemon? (enter number): ")) - 1
                            if 0 <= switch_choice_index < len(current_team) and current_team[switch_choice_index]["health"] > 0:
                                player1_current_pokemon_index = switch_choice_index
                                print(f"Player 1 switched to {current_team[player1_current_pokemon_index]['name']}.")
                                break # Exit the switch choice loop
                            else:
                                print("Invalid choice or Pokemon has fainted. Please enter a valid number.")
                        except ValueError:
                            print("Invalid input. Please enter a number.")
                else:
                    print("You have no other active Pokemons to switch to.")
                    # If no switch happens, the turn is effectively wasted or the player might be prompted again.
                    # For now, let's just narrate that they can't switch and the turn ends.
                    print("Player 1's turn ends.")
            elif action == "use powerup":
                if not player1_powerup_used:
                    # Calculate powerup damage (e.g., double the normal damage)
                    powerup_damage = calculate_damage(current_pokemon, opponent_pokemon, current_pokemon["type"][0]) * 2.0
                    print(f"Player 1 used a powerup! {current_pokemon['name']} unleashed a powerful attack!\n")
                    opponent_pokemon["health"] -= powerup_damage
                    print(f"{opponent_pokemon['name']} took {powerup_damage:.2f} damage.")
                    player1_powerup_used = True

                    if opponent_pokemon["health"] <= 0:
                        print(f"{opponent_pokemon['name']} fainted!\n")
                        if all(p["health"] <= 0 for p in opponent_team):
                            print("Player 1 wins!\n")
                            break # End battle
                        else:
                            # If the opponent's Pokemon fainted, the opponent needs to switch
                            player2_current_pokemon_index = next((i for i, p in enumerate(player2_pokemon_objects) if p["health"] > 0), len(player2_pokemon_objects))
                            if player2_current_pokemon_index < len(player2_pokemon_objects):
                                print(f"Player 2 sends out {player2_pokemon_objects[player2_current_pokemon_index]['name']}!\n")
                else:
                    print("You have already used your powerup in this battle.")
            else:
                print("Invalid action. Please choose attack, switch, or use powerup.")
                continue # Ask for input again if invalid action
        else:  # Player 2's actions
            action = input("Choose action (attack, switch, use powerup): ").lower()
            if action == "attack":
                # Simple attack for now - could expand to different moves later
                # For simplicity, let's assume the first type listed is the attack type
                attack_type = current_pokemon["type"][0]
                damage = calculate_damage(current_pokemon, opponent_pokemon, attack_type)
                print(f"{current_pokemon['name']} used a {attack_type}-type attack!")
                opponent_pokemon["health"] -= damage
                print(f"{opponent_pokemon['name']} took {damage:.2f} damage.") # Format damage to 2 decimal places

                if opponent_pokemon["health"] <= 0:
                    print(f"{opponent_pokemon['name']} fainted!")
                    # Check for remaining Pokemon
                    if all(p["health"] <= 0 for p in opponent_team): # Indented to be part of the if block
                        print("Player 2 wins!") # Indented to be part of the if block
                        break # End battle
                    else:
                        # If the opponent's Pokemon fainted, the opponent needs to switch
                        if turn == 2: # If Player 2 attacked and opponent fainted, Player 1 switches
                            # Find the index of the next available Pokemon for Player 1
                            player1_current_pokemon_index = next((i for i, p in enumerate(player1_pokemon_objects) if p["health"] > 0), len(player1_pokemon_objects))
                            if player1_current_pokemon_index < len(player1_pokemon_objects):
                                print(f"Player 1 sends out {player1_pokemon_objects[player1_current_pokemon_index]['name']}!\n")

            elif action == "switch":
                living_pokemons = [(i, p) for i, p in enumerate(current_team) if p["health"] > 0]
                if len(living_pokemons) > 1: # Check if there are other living pokemons to switch to
                    print("\nYour available Pokemons to switch to:")
                    for i, pokemon in enumerate(living_pokemons):
                        print(f"{i+1}. {pokemon['name']} (Health: {pokemon['health']:.2f}/{pokemon['original_health']})")
                    while True:
                        try:
                            switch_choice_index = int(input("Switch to which Pokemon? (enter number): ")) - 1
                            if 0 <= switch_choice_index < len(current_team) and current_team[switch_choice_index]["health"] > 0:
                                # Update the correct player's current pokemon index
                                if turn == 2:
                                    player2_current_pokemon_index = living_pokemons[switch_choice_index][0]

                                print(f"Player 2 switched to {current_team[player2_current_pokemon_index]['name']}.")
                                break # Exit the switch choice loop
                            else:
                                print("Invalid choice or Pokemon has fainted. Please enter a valid number.")
                        except ValueError:
                            print("Invalid input. Please enter a number.")
                elif len(living_pokemons) == 1 and current_team[current_pokemon_index]["health"] > 0:
                    print("You only have one active Pokemon. Cannot switch.")
                else: # No living pokemons to switch to
                    print("You have no other active Pokemons to switch to.")

            elif action == "use powerup":
                if not player2_powerup_used:
                    # Calculate powerup damage (e.g., double the normal damage)
                    powerup_damage = calculate_damage(current_pokemon, opponent_pokemon, current_pokemon["type"][0]) * 2.0
                    print(f"Player 2 used a powerup! {current_pokemon['name']} unleashed a powerful attack!\n")
                    opponent_pokemon["health"] -= powerup_damage
                    print(f"{opponent_pokemon['name']} took {powerup_damage:.2f} damage.\n")
                    player2_powerup_used = True

                    if opponent_pokemon["health"] <= 0:
                        print(f"{opponent_pokemon['name']} fainted!\n")
                        if all(p["health"] <= 0 for p in opponent_team):
                            print("Player 2 wins!\n")
                            break # End battle
                        else:
                            # If the opponent's Pokemon fainted, the opponent needs to switch
                            player1_current_pokemon_index = next((i for i, p in enumerate(player1_pokemon_objects) if p["health"] > 0), len(player1_pokemon_objects))
                            if player1_current_pokemon_index < len(player1_pokemon_objects):
                                print(f"Player 1 sends out {player1_pokemon_objects[player1_current_pokemon_index]['name']}!\n")
                else:
                    print("You have already used your powerup in this battle.")
            else:
                print("Invalid action. Please choose attack, switch, or use powerup.\n")
                continue # Ask for input again if invalid action

        # Dynamic Narration after each turn
        print("\n--- Narration ---")
        if current_pokemon["health"] / current_pokemon["original_health"] < 0.3 and current_pokemon["health"] > 0:
            print(f"Looks like {current_pokemon['name']} is in trouble!")
        if opponent_pokemon["health"] / opponent_pokemon["original_health"] < 0.3 and opponent_pokemon["health"] > 0:
             print(f"The opponent's {opponent_pokemon['name']} is looking weak!")
        if current_pokemon["health"] <= 0:
            print(f"{current_pokemon['name']} has fainted!")
        if opponent_pokemon["health"] <= 0:
             print(f"{opponent_pokemon['name']} has fainted!")
        # Add other creative narrations here, e.g., based on damage dealt, type effectiveness, etc.
        # Example: If a super effective hit landed in this turn (you'd need to track this)
        # print("Wow! What a super effective hit!")
        # Example: If a lot of damage was dealt in a single turn (you'd need to track this)
        # print("That was a powerful attack!")


        time.sleep(1) # Pause between turns
        turn = 3 - turn # Switch turn (1 -> 2, 2 -> 1)

    # Determine the winner
    if all(p["health"] <= 0 for p in player1_pokemon_objects):
        print("Player 2 wins!")
    elif all(p["health"] <= 0 for p in player2_pokemon_objects):
        print("Player 1 wins!")        

if __name__ == "__main__":
    all_pokemon_names = get_pokemon_list(pokemons)
    player1_team, player2_team = select_pokemons(all_pokemon_names)
    pokemon_battle(player1_team, player2_team, pokemons)
