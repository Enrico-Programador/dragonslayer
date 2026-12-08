

import os


def Choose():
    i = 0
    path = "./campaign"
    list_dir = os.listdir(path='./campaign')
    print("Now choose your campaign:")
    for file in list_dir:
        i += 1
        print(f"{i}. {file[:-4]}")
        #if "txt" in file:
            #print(file)
            #f = open(f"{path}/{file}", 'r')
            #file_contents = f.read()
            #print(file_contents)