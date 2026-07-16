import random


# User has to guess the random number between the min and max number parameters
class NumberGuessingGame:
    def __init__(self, min, max):
        """Initiate the object's attributes"""
        self.minNumber = min
        self.maxNumber = max
        self.number = random.randint(self.minNumber, self.maxNumber)

    def outputNumber(self):
        """Print the number that the user has to guess"""
        print(self.number)

    def getUserInput(self):
        """Get the user's input"""
        return input(f"Guess a number between {self.minNumber} and {self.maxNumber}: ")


game1 = NumberGuessingGame(1, 5)

print(game1.getUserInput())
