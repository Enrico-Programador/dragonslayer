
from dice import Dice


class Adventurer():
    def __init__(self, player):
        self.player = player
        self.name = player.name
        self.potions = 2
        self.xp = 0
        self.health = player.baseHealth
        self.skills = player.baseSkills

    def basicAttack(self):
        dmg = Dice(1).rollD2()
        print(f"{self.name} deal {dmg} damage.")

    def drinkPotion(self):
            heal = Dice(1 * self.player.level).rollD6()
            print(f"{self.name} heal {heal} damage.")
            self.potions = self.potions - 1
            self.health = self.health + heal