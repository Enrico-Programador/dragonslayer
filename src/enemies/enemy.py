from dice import Dice
from player_input import combat


class Enemy():
    def __init__(self, level):
        self.level = level
        self.health = 1
        self.name = "Training Dummy"
        self.is_alive = self.health > 0

    def alive_check(self):
        if self.is_alive==False:
            return 
        
        self.is_alive = self.health > 0
        if self.is_alive==False:
            print(f"{self.name} is dead")
            self.name = f"Dead {self.name}"
            return

    def attack(self, other):
            self.alive_check()
            if self.is_alive == False:
                 return
            dmg = Dice(1).rollD2()
            print(f"{self.name} deal {dmg} damage to {other.name}.")
            other.health = other.health - dmg
            print(f"{other.name}s health {other.health}")