import random


class NumberGuessingGame:
    def __init__(self, min, max):
        self.minNumber = min
        self.maxNumber = max
        self.number = random.randint(self.minNumber, self.maxNumber)

    def outputNumber(self):
        print(self.number)


game1 = NumberGuessingGame(1, 5)

game1.outputNumber()
