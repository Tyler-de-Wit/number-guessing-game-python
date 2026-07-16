import random


# User has to guess the random number between the min and max number parameters
class NumberGuessingGame:
    def __init__(self, min=1, max=10):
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

        # Welcome user to game and prompt for a config change
        print("Welcome to number guessing game!")
        userConfig = input(
            "Press 'Enter' to continue or type 'config' to customise the min and max number: "
        )

        # Handle config change
        if userConfig == "config":

            # Get custom min number cast it to an int and overwrite the default attribute
            minNumber = input("What minimum number would you like: ")
            minNumber = int(minNumber)
            self.minNumber = minNumber

            # Get custom max number cast it to an int and overwrite the default attribute
            maxNumber = input("What maximum number would you like: ")
            maxNumber = int(maxNumber)
            self.maxNumber = maxNumber

            # Overwrite the number set by the default parameters
            self.number = random.randint(minNumber, maxNumber)

        # Get user's guess, validate the guess and provide a result message
        while True:
            self.getUserInput()
            if self.handleUserInput() == True:
                print("Congratulations you guessed the number correctly!")
                break
            else:
                print("Your guess was incorrect")
                continue


game1 = NumberGuessingGame()
game1.main()
