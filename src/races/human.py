from races.race import Races

class Human(Races):
    def __init__(self, name):
        super().__init__(name)
        self.baseHealth = 10
        self.baseSkills = 2
        self.race = "Human"
        self.level = 1