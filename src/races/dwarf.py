from races.race import Races

class Dwarf(Races):
    def __init__(self, name):
        super().__init__(name)
        self.baseHealth = 12
        self.baseSkills = 1
        self.race = "Dwarf"

    def level_up(self):
        self.level = self.level + 1
        self.baseHealth = self.baseHealth + 3
        self.baseSkills = self.baseSkills + 0