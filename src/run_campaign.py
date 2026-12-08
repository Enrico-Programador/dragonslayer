

import os
from character_creation import Create_Character
from classes.base import Adventurer
from dice import Dice
from races.human import Human
#from races.race import Races


def run_campaign():
    print("Welcome to dragonslayer!\nThis is a RPG text based rpg game.\n")

    player = Create_Character()
    player_1 = player[1](player[0])
    player_1_class = Adventurer(player_1)
    player_1_class.drinkPotion()
    
    
    
        