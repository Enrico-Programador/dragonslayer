

def combat(player, enemy, ally=None):
    try:
        action = int(input("1. Attack  2. Skills  3. Potion  4. Flee  5. Character Sheet\n"))
        if action == 1:
            print("You are attacking!")
            [print(f"{i+1} {enemy[i].name} || {enemy[i].health} health") for i in range(len(enemy))]
            choice1 = int(input("Choose an enemy to attack:"))
            player.basicAttack(enemy[choice1-1], [player, enemy, ally])
            [enemy[i].alive_check() for i in range(len(enemy))]

    except ValueError:
        return combat(player, enemy, ally)