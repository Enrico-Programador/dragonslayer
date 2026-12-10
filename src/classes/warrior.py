
from classes.base import Adventurer
from dice import Dice
from player_input import player_combat


class Warrior(Adventurer):
    def __init__(self, player):
        super().__init__(player)
        self.job = "Warrior"
        
    def basicAttack(self, target, combat_info):
        if target.is_alive == False:
            print(f"\n{target.name} is dead. Choose another target\n")
            return player_combat(combat_info[0], combat_info[1], combat_info[2])
        
        dmg = Dice(self.player.level).rollD10() #this is the only camp that changes when creating an ability

        print(f"\n{self.name} deal {dmg} damage to {target.name}.")
        target.health = target.health - dmg
        if target.health<0:
             target.health=0
        print(f"{target.name}s health {target.health}\n")