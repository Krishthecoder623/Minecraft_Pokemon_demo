import random

soccer_players = [
    "Lionel Messi",
    "Cristiano Ronaldo",
    "Neymar Jr.",
    "Kylian Mbappé",
    "Robert Lewandowski",
    "Mohamed Salah",
    "Kevin De Bruyne",
    "Erling Haaland",
    "Luka Modrić",
    "Harry Kane"
]

random_players = random.sample(soccer_players, 2)

for player in random_players:
    print(player)