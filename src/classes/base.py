from dice import Dice
from player_input import player_combat


class Adventurer():
    def __init__(self, player):
        self.player = player
        self.name = player.name
        self.potions = 2
        self.xp = 0
        self.health = player.baseHealth
        self.skills = player.baseSkills
        self.job = "Aventurer"

    def basicAttack(self, target, combat_info):
        if target.is_alive == False:
            print(f"\n{target.name} is dead. Choose another target\n")
            return player_combat(combat_info[0], combat_info[1], combat_info[2])
        
        dmg = Dice(1).rollD10() #this is the only camp that changes when creating an ability

        print(f"\n{self.name} deal {dmg} damage to {target.name}.")
        target.health = target.health - dmg
        if target.health<0:
             target.health=0
        print(f"{target.name}s health {target.health}\n")

    def drinkPotion(self):
            heal = Dice(self.player.level).rollD6()
            print(f"\n{self.name} heal {heal} damage.")
            self.potions = self.potions - 1
            self.health = self.health + heal
            if self.health>self.player.baseHealth:
                 self.health = self.player.baseHealth
            print(f"{self.name} total health: {self.health}.\n")