from races.race import Races

class Human(Races):
    def __init__(self, name):
        super().__init__(name)
        self.baseHealth = 10
        self.baseSkills = 2
        self.race = "Human"

    def level_up(self):
        self.level = self.level + 1
        self.baseHealth = self.baseHealth + 2
        self.baseSkills = self.baseSkills + 1