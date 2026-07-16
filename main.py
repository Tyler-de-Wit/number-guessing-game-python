import random


class NumberGuessingGame:
    def __init__(self, min, max):
        self.minNumber = min
        self.maxNumber = max
        self.number = random.randint(self.minNumber, self.maxNumber)

    def outputNumber(self):
        print(self.number)

    def getUserInput(self):
        return input(f"Guess a number between {self.minNumber} and {self.maxNumber}: ")


game1 = NumberGuessingGame(1, 5)

print(game1.getUserInput())
