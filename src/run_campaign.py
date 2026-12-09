import os
from character_creation import Create_Character
from classes.base import Adventurer
from dice import Dice
from enemies.goblin import Goblin
from player_input import combat
from races.human import Human
#from races.race import Races


def run_campaign():
    print("Welcome to dragonslayer!\nThis is a RPG text based rpg game.\n")

    player = Create_Character()
    player_1 = player[1](player[0])
    player_1_class = Adventurer(player_1)
    #player_1_class.drinkPotion()
    goblin = Goblin(1)
    goblinJunior = Goblin(1)
    goblinJunior.name = "Goblin Junior"
    while player_1_class.health>0:
        combat(player_1_class, [goblin, goblinJunior])
        goblin.attack(player_1_class)
        goblinJunior.attack(player_1_class)