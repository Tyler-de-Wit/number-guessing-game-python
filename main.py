import random


# User has to guess the random number between the min and max number parameters
class NumberGuessingGame:
    def __init__(self, min, max):
        """Initiate the object's attributes"""

        self.minNumber = min
        self.maxNumber = max
        self.number = random.randint(self.minNumber, self.maxNumber)
        self.userInput = None

    def outputNumber(self):
        """Print the number that the user has to guess"""

        print(self.number)

    def getUserInput(self):
        """Get the user's input, cast it to an int and store it as an attribute"""

        userInput = input(
            f"Guess a number between {self.minNumber} and {self.maxNumber}: "
        )
        self.userInput = int(userInput)

    def handleUserInput(self):
        """Check if the user's input matches the number"""

        if self.userInput == self.number:
            return True
        else:
            return False

    def main(self):
        """Main loop for the game"""

        while True:
            self.getUserInput()
            if self.handleUserInput() == True:
                print("Congratulations you guessed the number correctly!")
                break
            else:
                print("Your guess was incorrect")
                continue


game1 = NumberGuessingGame(1, 5)
game1.main()
