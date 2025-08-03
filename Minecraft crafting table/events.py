import random

def create_random_event(player):
    events = [
        {
            "description": "You are thirsty. You need to find a source of water.",
            "solution": "Find a river, lake, or other water source and drink from it.",
            "skill": "Survival Instincts"
        },
        {
            "description": "You are hungry and need to find food.",
            "solution": "Hunt animals, gather wild plants, or fish.",
            "skill": "Foraging/Hunting"
        },
        {
            "description": "You are lost and need to find your way back to a familiar location.",
            "solution": "Use landmarks, the sun/stars, or a compass (if available) to navigate.",
            "skill": "Navigation"
        },
        {
            "description": "You are cold and need to find shelter or build a fire.",
            "solution": "Find a cave, build a shelter, or gather resources to make a fire.",
            "skill": "Shelter Building/Fire Making"
        },
        {
            "description": "You are injured and need to treat your wounds.",
            "solution": "Craft bandages or splints from available resources, or find medicinal plants.",
            "skill": "First Aid"
        }
    ]
    event = random.choice(events)
    print(f"Random Event: {event['description']}")
    # In a real game, you would add logic here to check if the player successfully solves the event.
    # For now, we'll just print the solution.
    print(f"Solution: {event['solution']}")
    print(f"Required Skill: {event['skill']}")
    return event

if __name__ == '__main__':
    # Example usage:
    create_random_event("player1") # Replace "player1" with your player object
