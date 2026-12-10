from races.dwarf import Dwarf
from races.elf import Elf
from races.human import Human


def Create_Character():
    player = []
    player_name = input("First choose your name: ")
    player.append(player_name)
    races = [Human, Elf, Dwarf]
    
    print(f"{races[0](player_name).race}: type 0\n{races[1](player_name).race}: type 1\n{races[2](player_name).race}: type 2")
    player_race = -1
    while(player_race not in (0, 1, 2)):
        try:
            player_race = int(input("Now choose your race: "))
            if player_race not in (0, 1, 2):
                print("Type one of the correct numbers!")
            else:
                confirm = input(f"Your race is {races[player_race](player_name).race}. Type y to confirm or any key to return: ")
                if confirm == "y":
                    break
                else:
                    player_race = -1
        except ValueError:
            print("Please enter a number, not text.")
    player.append(races[player_race])
    return player
#example of a return value Dwarf("Jojo")