from races.race import Races

class Elf(Races):
    def __init__(self, name):
        super().__init__(name)
        self.health = 80
        self.ability = 5
        self.race = "Elf"