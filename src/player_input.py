
def player_combat(player, enemy, ally=None):
    try:
        action = int(input("\n\n1. Attack  2. Skills  3. Potion  4. Flee  5. Character Sheet  6. Check Enemies\n"))
        if action == 1:
            print("You are attacking!")
            choice1 = int(input("Choose an enemy to attack: "))
            player.basicAttack(enemy[choice1-1], [player, enemy, ally])

        elif action == 3:
            player.drinkPotion()

        elif action == 6:
            [print(f"{i+1} {enemy[i].name} || {enemy[i].health} health") for i in range(len(enemy))]
            return player_combat(player, enemy, ally)
        
        else:
            return player_combat(player, enemy, ally)
    except ValueError:
        return player_combat(player, enemy, ally)