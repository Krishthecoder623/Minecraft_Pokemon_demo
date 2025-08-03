import random

marvel_characters = [
    "Spider-Man", "Iron Man", "Captain America", "Thor", "Hulk",
    "Black Widow", "Doctor Strange", "Black Panther", "Wolverine", "Deadpool"
]

planets = [
    "Mercury", "Venus", "Earth", "Mars", "Jupiter",
    "Saturn", "Uranus", "Neptune"
]

situations = [
    "trying to find a way back to Earth after their spaceship broke down",
    "battling an alien creature that is threatening the planet",
    "searching for a powerful artifact hidden on the planet's surface",
    "stranded after a wormhole transported them unexpectedly",
    "trying to understand the strange energy readings they are detecting",
    "dealing with the extreme weather conditions of the planet"
]

random_character = random.choice(marvel_characters)
random_planet = random.choice(planets)
random_situation = random.choice(situations)

print(f"{random_character} is stuck on {random_planet}, {random_situation}.")