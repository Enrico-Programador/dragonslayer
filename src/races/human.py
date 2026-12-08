from races.race import Races

class Human(Races):
    def __init__(self, name):
        super().__init__(name)
        self.health = 100
        self.ability = 3
        self.race = "Human"