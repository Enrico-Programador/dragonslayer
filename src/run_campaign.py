import os
from character_creation import Create_Character
from classes.base import Adventurer
from dice import Dice
from enemies.goblin import Goblin
from event_handler import combat
from races.dwarf import Dwarf
from races.human import Human
#from races.race import Races


def run_campaign():
    print("Welcome to dragonslayer!\nThis is a RPG text based rpg game.\n")
    
#this is the character creator, is removed for tests
    #player = Create_Character()
    #player_1 = player[1](player[0])
    #player_1_class = Adventurer(player_1)
    gameState = True
    #players_on_the_campaign = [player_1_class]
#do not remove or change the above
    
    players_on_the_campaign = [Adventurer(Dwarf("jojo"))]
    enemies = [Goblin(1), Goblin(1)]
    while gameState == True:
        #players and enemies will always be passed as lists
        gameState = combat(players_on_the_campaign, enemies)
        break
    if gameState == False:
        print("Game Over!")
    if gameState == True:
        print("You won!")
