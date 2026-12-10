from races.race import Races

class Elf(Races):
    def __init__(self, name):
        super().__init__(name)
        self.baseHealth = 8
        self.baseSkills = 3
        self.race = "Elf"

    def level_up(self):
        self.level = self.level + 1
        self.baseHealth = self.baseHealth + 1
        self.baseSkills = self.baseSkills + 2