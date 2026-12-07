

import os


def run_campaign():
    path = "./campaign"
    list_dir = os.listdir(path='./campaign')
    print("Welcome to dragonslayer!\nThis is a RPG text based rpg game.\nNow choose your campaign:")
    i = 0

    
    for file in list_dir:
        i += 1
        print(f"{i}. {file[:-4]}")
        #if "txt" in file:
            #print(file)
            #f = open(f"{path}/{file}", 'r')
            #file_contents = f.read()
            #print(file_contents)
        