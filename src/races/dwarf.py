from races.race import Races

class Dwarf(Races):
    def __init__(self, name):
        super().__init__(name)
        self.baseHealth = 12
        self.baseSkills = 1
        self.race = "Dwarf"
        self.level = 1