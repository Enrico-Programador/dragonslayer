import random

class Dice():
    def __init__(self, rolls):
        self.rolls = rolls

    def rollD2(self):
        total = 0
        for i in range(self.rolls):
            r = random.choice([1, 2])
            print(f"Rolled a {r}!")
            total = total + r
        print(f"Total: {total}")
        return total
    
    def rollD4(self):
                total = 0
                for i in range(self.rolls):
                    r = random.choice([1, 2, 3, 4])
                    print(f"Rolled a {r}!")
                    total = total + r
                print(f"Total: {total}")
                return total

    def rollD6(self):
            total = 0
            for i in range(self.rolls):
                r = random.choice([1, 2, 3, 4, 5, 6])
                print(f"Rolled a {r}!")
                total = total + r
            print(f"Total: {total}")
            return total

    def rollD10(self):
                total = 0
                for i in range(self.rolls):
                    r = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
                    print(f"Rolled a {r}!")
                    total = total + r
                print(f"Total: {total}")
                return total