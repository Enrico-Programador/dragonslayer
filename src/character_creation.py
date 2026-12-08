

def Create_Character():
    player = []
    player_name = input("First choose your name: ")
    player.append(player_name)
    print("Human: type 0\nElf: type 1\nDwarf: type 2")
    player_race = -1
    while(player_race not in (0, 1, 2)):
        try:
            player_race = int(input("Now choose your race: "))
            if player_race not in (0, 1, 2):
                print("Type one of the correct numbers!")
        except ValueError:
            print("Please enter a number, not text.")
    player.append(player_race)
    return player