from races.race import Races

class Elf(Races):
    def __init__(self, name):
        super().__init__(name)
        self.baseHealth = 8
        self.baseSkills = 3
        self.race = "Elf"
        self.level = 1