import random
import sys

def start_game():
    print("Welcome to the year 3020, where planet earth is infested with zombies...You're the chosen one, if you can wipe them all out, the earth will restore back to normal")
    
    gender = input("Are you a boy or a girl? ").lower()
    if gender == "boy":
        character_name = "Jake"
        print("Great! Your character's name is Jake")
    elif gender == "girl":
        character_name = "Jess"
        print("Great! Your character's name is Jess")
    else:
        print("Invalid input. Please enter boy or girl.")
        sys.exit()

    print("Choose your weapon:")
    print("1. Assault rifle")
    print("2. Shotgun")
    print("3. Pistol")
    print("4. Submachine gun")
    
    weapon_choice = input("Enter the number of your chosen weapon: ")
    weapons = {
        "1": "Assault rifle",
        "2": "Shotgun",
        "3": "Pistol",
        "4": "Submachine gun"
    }
    
    if weapon_choice in weapons:
        chosen_weapon = weapons[weapon_choice]
        print(f"You have chosen the {chosen_weapon}.")
    else:
        print("Invalid weapon choice.")
        sys.exit()
        
    print("Choose your power-up:")
    print("1. Full wipe")
    print("2. Invisibility")
    print("3. Health restoration")
    
    powerup_choice = input("Enter the number of your chosen power-up: ")
    powerups = {
        "1": "Full wipe",
        "2": "Invisibility",
        "3": "Health restoration"
    }
    
    if powerup_choice in powerups:
        chosen_powerup = powerups[powerup_choice]
        print(f"You have chosen the {chosen_powerup} power-up.")
    else:
        print("Invalid power-up choice.")
        sys.exit()

    print("Where would you like to begin your journey?")
    print("1. United States (Hard)")
    print("2. Belgium (Medium)")
    print("3. Japan (Easy)")
    print("4. India (Hard)")
    
    location_choice = input("Enter the number of your starting location: ")
    locations = {
        "1": {"country": "United States", "difficulty": "Hard", "points": ["New York City", "Los Angeles", "Chicago", "Houston", "Phoenix"]},
        "2": {"country": "Belgium", "difficulty": "Medium", "points": ["Brussels", "Antwerp", "Ghent", "Bruges", "Liege"]},
        "3": {"country": "Japan", "difficulty": "Easy", "points": ["Tokyo", "Osaka", "Kyoto", "Sapporo", "Fukuoka"]},
        "4": {"country": "India", "difficulty": "Hard", "points": ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata"]}
    }
    
    if location_choice in locations:
        chosen_location = locations[location_choice]
        starting_point = random.choice(chosen_location["points"])
        print(f"You will begin your journey in {starting_point}, {chosen_location['country']}.")
        
        if chosen_location["country"] == "Belgium":
            belgium_adventure(character_name, chosen_weapon, starting_point, chosen_powerup)
        elif chosen_location["country"] == "United States":
            united_states_adventure(character_name, chosen_weapon, starting_point, chosen_powerup)
        elif chosen_location["country"] == "Japan":
            japan_adventure(character_name, chosen_weapon, starting_point, chosen_powerup)
        elif chosen_location["country"] == "India":
            india_adventure(character_name, chosen_weapon, starting_point, chosen_powerup)

    else:
        print("Invalid location choice.")
        sys.exit()
        
    # Removed the "Good luck" message from here

def belgium_adventure(character_name, weapon, start_point, powerup):
    print(f"-- Belgium Adventure --")
    print(f"You find yourself in {start_point}, Belgium. The streets are eerily quiet, but the distant moans of the infected fill the air.")
    print("Good luck, hero, you're our only hope....") # Moved the "Good luck" message here

    # Scene 1: Initial encounter
    print("As you cautiously move through the deserted streets, you spot a small group of zombies shuffling towards you.")
    print("What do you do?")
    print("1. Engage the zombies with your weapon.")
    print("2. Try to sneak past them.")

    choice1 = input("Enter your choice: ")

    if choice1 == "1":
        print(f"You raise your {weapon} and open fire...")
        # Add outcome based on weapon and possibly a dice roll
        print("You managed to take down a few, but more are coming!")
        
        # Scene 2: More zombies and power-up option
        print("A large horde of zombies is approaching rapidly!")
        print("What do you do?")
        print("1. Keep firing with your weapon.")
        print("2. Use your {powerup} power-up.")
        print("3. Try to find cover.")

        choice2 = input("Enter your choice: ")

        if choice2 == "1":
            print("You continue to fire, but you are quickly overwhelmed.")
            # This could lead to a bad ending or losing health/ammo
        elif choice2 == "2":
            print(f"You activate your {powerup} power-up!")
            # Implement power-up effect
            if powerup == "Full wipe":
                print("A wave of energy emanates from you, disintegrating all nearby zombies!")
                # Lead to a positive outcome scene
            elif powerup == "Invisibility":
                print("You become invisible, and the horde passes by without noticing you.")
                # Lead to a scene where you can escape or reposition
            elif powerup == "Health restoration":
                print("Your wounds heal rapidly, and you feel re-energized.")
                # Restore health (we need to implement a health system later)
                print("Now is your chance to escape!")
                # Lead to a scene where you can escape or fight remaining stragglers

        elif choice2 == "3":
            print("You try to find cover, but the zombies are too fast.")
            # This could lead to a difficult fight or taking damage
        else:
            print("Invalid choice. The horde overtakes you.")
            # Lead to a bad ending

    elif choice1 == "2":
        print("You attempt to silently move through the shadows...")
        # Add outcome based on stealth success/failure
        print("You successfully slipped past the initial group, but you hear sounds from a nearby alley.")
        # Lead to another scene (which could also include a power-up option)
    else:
        print("Invalid choice. The zombies are upon you!")
        # Lead to a bad ending or a difficult fight

def united_states_adventure(character_name, weapon, start_point, powerup):
    print(f"-- United States Adventure --")
    print(f"You arrive in {start_point}, United States. The chaos here is on another level, with hordes of infected roaming freely.")
    print("Good luck, hero, you're our only hope....") # Added the "Good luck" message here
    # Add initial scene and choices for United States
    pass # Placeholder

def japan_adventure(character_name, weapon, start_point, powerup):
    print(f"-- Japan Adventure --")
    print(f"Your journey begins in {start_point}, Japan. While the initial situation seems calmer, threats still lurk around every corner.")
    print("Good luck, hero, you're our only hope....") # Added the "Good luck" message here
    # Add initial scene and choices for Japan
    pass # Placeholder

def india_adventure(character_name, weapon, start_point, powerup):
    print(f"-- India Adventure --")
    print(f"You find yourself in {start_point}, India. The sheer population density makes this a challenging starting point.")
    print("Good luck, hero, you're our only hope....") # Added the "Good luck" message here
    # Add initial scene and choices for India
    pass # Placeholder

start_game()