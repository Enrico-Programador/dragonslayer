from dice import Dice
from player_input import combat


class Adventurer():
    def __init__(self, player):
        self.player = player
        self.name = player.name
        self.potions = 2
        self.xp = 0
        self.health = player.baseHealth
        self.skills = player.baseSkills

    def basicAttack(self, other, alive_check):
        if other.is_alive == False:
            print("Choose another target")
            return combat(alive_check[0], alive_check[1], alive_check[2])
        
        dmg = Dice(1).rollD10()
        print(f"{self.name} deal {dmg} damage to {other.name}.")
        other.health = other.health - dmg
        if other.health<0:
             other.health=0
        print(f"{other.name}s health {other.health}")

    def drinkPotion(self):
            heal = Dice(1 * self.player.level).rollD6()
            print(f"{self.name} heal {heal} damage.")
            self.potions = self.potions - 1
            self.health = self.health + heal