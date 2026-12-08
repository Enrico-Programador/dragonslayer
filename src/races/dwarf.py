from races.race import Races

class Dwarf(Races):
    def __init__(self, name):
        super().__init__(name)
        self.health = 120
        self.ability = 1
        self.race = "Dwarf"