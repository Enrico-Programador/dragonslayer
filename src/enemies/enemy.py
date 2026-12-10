import random
from dice import Dice
from level_up import gainXP


class Enemy():
    def __init__(self, level):
        self.level = level
        self.health = 1
        self.name = "Training Dummy"
        self.is_alive = self.health > 0
        self.xp = 1 * self.level

    def alive_check(self, players):
        if self.is_alive==False:
            return 
        self.is_alive = self.health > 0
        if self.is_alive==False:
            gainXP(self.xp, players)
            print(f"{self.name} is dead")
            return

    def attack(self, players):
            self.alive_check(players)
            target = random.choice(players)
            if self.is_alive == False:
                 return
            print(f"\n{self.name} attacks {target.name}.")

            dmg = Dice(self.level).rollD2()

            print(f"{self.name} deal {dmg} damage to {target.name}.")
            target.health = target.health - dmg
            if target.health<0:
                target.health=0
            print(f"{target.name}s health {target.health}\n")