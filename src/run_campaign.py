

import os
from character_creation import Create_Character


def run_campaign():
    path = "./campaign"
    list_dir = os.listdir(path='./campaign')
    print("Welcome to dragonslayer!\nThis is a RPG text based rpg game.\n")
    i = 0

    player = Create_Character()
    print("Now choose your campaign:")
    for file in list_dir:
        i += 1
        print(f"{i}. {file[:-4]}")
        #if "txt" in file:
            #print(file)
            #f = open(f"{path}/{file}", 'r')
            #file_contents = f.read()
            #print(file_contents)
        