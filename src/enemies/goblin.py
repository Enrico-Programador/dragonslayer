

from dice import get_random_name
from enemies.enemy import Enemy


class Goblin(Enemy):
    def __init__(self, level):
        super().__init__(level)
        self.name = "Goblin " + get_random_name()
        self.health = 8
        self.xp = 3 * self.level
