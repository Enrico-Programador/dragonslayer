

from dice import Dice
from enemies.enemy import Enemy


class Goblin(Enemy):
    def __init__(self, level):
        super().__init__(level)
        self.name = "Goblin"
        self.health = 8
