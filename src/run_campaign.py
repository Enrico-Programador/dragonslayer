

import os
from character_creation import Create_Character
from races.human import Human
#from races.race import Races


def run_campaign():
    print("Welcome to dragonslayer!\nThis is a RPG text based rpg game.\n")

    player = Create_Character()
    print(player)
    john = player[1](player[0])
    print(john.health)
    
        