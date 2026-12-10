
import time

from level_up import LevelUp
from player_input import player_combat


def combat(players, enemies):

    total_health = is_alive(players)
    enemy_health = is_alive(enemies)
    won_combat = True
    print("Entering combat!\n")
    while total_health>0:
        for p in range(len(players)):
            [print(f"{i+1} {enemies[i].name} || {enemies[i].health} health") for i in range(len(enemies))]
            time.sleep(1)
            player_combat(players[p], enemies)
            time.sleep(1)
            [enemies[i].alive_check(players) for i in range(len(enemies))]
            #players[p] = LevelUp(players[p])
            print(players[p].job)

        for enemy in enemies:
            time.sleep(1)
            enemy.attack(players)
            time.sleep(1)

        total_health = is_alive(players)
        enemy_health = is_alive(enemies)

        if enemy_health <= 0:
            time.sleep(1)
            print("You defeated the enemies.")
            won_combat = True
            break
        if total_health <= 0:
            time.sleep(1)
            print("You lose :(")
            won_combat = False
            break

    return won_combat
            

def is_alive(characters):
    total_health = 0
    for character in characters:
        total_health = total_health + character.health
    return total_health

