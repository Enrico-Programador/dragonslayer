

import time

from classes.base import Adventurer
from classes.warrior import Warrior
from races.dwarf import Dwarf


xp_threshold = {
    1: 5,
    2: 10,
    3: 20,
    4: 40,
    5: 80,
}

def LevelUp(player):
    if player.xp>=xp_threshold[player.player.level]:
        player.xp = player.xp - xp_threshold[player.player.level]
        player.player.level = player.player.level + 1
        
        print(f"You leveled up!")
        print(f"Your level {player.player.level}")
        if player.player.level == 2:
            print("You can now choose your class:")
            player = chooseClass(player)
        return LevelUp(player)
    else:
        return player

def chooseClass(player):
    try:
        action = int(input("1. Warrior   2. Mage   3. Rogue   4. Priest\n"))
        if action == 1:
            player = Warrior(player.player)
            return player
    except ValueError:
        chooseClass(player) 

def gainXP(xpValue, players):
    for p in range(len(players)):
        players[p].xp = players[p].xp + xpValue
        print(f"{xpValue} XP gained")
        players[p] = LevelUp(players[p])
        