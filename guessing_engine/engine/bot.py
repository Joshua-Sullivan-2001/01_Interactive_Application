# bot.py: manages the bot's guessing logic and strategy

# This module script defines two classes binaryBot and randomBot which implement different strategies for guessing a number in the game. The binaryBot class uses a binary search strategy to efficiently narrow down the range of possible numbers based on feedback from the game while the randomBot class makes random guesses within the valid range without any specific strategy. Both classes have methods to pick guesses and play the game until the correct number is guessed or the maximum number of attempts is reached.

# TODO: add Doxygen-style comments to this module "bot.py".
# TODO: create a shared Bot base class (like Sorter and Display) holding the play method so each strategy only needs its own pickGuess. The play method is currently copied word for word in binaryBot and randomBot.
# TODO: rename binaryBot and randomBot to BinaryBot and RandomBot to follow the PEP 8 naming style for classes and update every import in main.py, simulation.py and the tests.
# TODO: implement a bot that uses a linear search strategy. It starts from the minimum value and guesses each number in turn until it finds the correct one or runs out of attempts. This gives a worst case baseline to compare the other bots against.
# TODO: implement a bot that uses a hybrid strategy combining binary search and random guessing. It uses binary search to narrow down the range and then switches to random guessing inside that range.
# TODO: implement a bot that uses a machine learning approach to learn from previous games and adjust its future guesses based on the patterns it finds.
# TODO: read the low and high starting values from the Game instead of the minValue and maxValue globals in validator.py so the bots keep working if the secret number range becomes configurable.
# TODO: make loopStop configurable from config.json and consider working it out from the size of the range instead of the fixed value of 40.
# TODO: let randomBot accept its own random.Random instance so it can be seeded on its own without changing the global random state.
# TODO: keep a list of every guess the bot makes so "Watch a Bot Game" can show each guess and hint step by step, with an optional delay between guesses.
# TODO: handle an unexpected outcome from validateUserGuess (anything other than tooLow, tooHigh or correct) by raising an error or logging it instead of silently guessing again.
# TODO: provide a user interface for users to select and customize the bot's strategy, such as the maximum number of attempts or the range of possible numbers.
# TODO: make the bot's strategy configurable through config.json or command-line arguments so users can switch between strategies without changing the code.
# TODO: review and test the bots against edge cases such as a secret at minValue or maxValue and a range of only one number, and add error handling where needed.

# Import inbuilt random module to generate random guesses for the bot.

import random

# Import the self-defined modules from the engine folder to access the game and validator functionalities.

from engine.game import tooHigh, tooLow, correct
from engine.validator import minValue, maxValue

# A global variable that defines the maximum number of attempts the bot can make before stopping its guessing loop. This is to prevent the bot from running indefinitely in case it cannot find the correct number within a reasonable number of guesses.

loopStop = 40

# The binaryBot class which implements a bot that uses a binary search strategy to guess the correct number in the game. The bot narrows down the range of possible numbers based on feedback from the game making it efficient in finding the correct answer within a limited number of guesses.

class binaryBot:
    
    """This class implements a bot that uses a binary search strategy to guess the correct number in the game. The bot narrows down the range of possible numbers based on feedback from the game making it efficient in finding the correct answer within a limited number of guesses."""
    
    # This function picks a guess based on the current low and high range using a binary search strategy. It calculates the midpoint of the range and returns it as the bot's guess [1]. This approach allows the bot to efficiently narrow down the possible numbers by halving the search space with each guess.
    
    def pickGuess(self, low, high):
        
        """This function picks a guess based on the current low and high range using a binary search strategy. It calculates the midpoint of the range and returns it as the bot's guess. This approach allows the bot to efficiently narrow down the possible numbers by halving the search space with each guess"""
        
        # [1] Calculate the midpoint of the current range and return it as the bot's guess. This is done by adding the low and high values and performing division by 2 to get the average value which represents the middle of the range.
        
        return(low + high) // 2
    
    # This function plays the game using the binary search strategy until the correct number is guessed or the maximum number of attempts is reached. It maintains a low and high range for possible guesses and updates these values based on feedback from the game [1]. The bot continues to make guesses [2] until it either finds the correct number or exhausts its allowed attempts [3] at which point it returns the number of guesses made or None if unsuccessful [4].
    
    def play(self, currentGame):
        
        """This function plays the game using the binary search strategy until the correct number is guessed or the maximum number of attempts is reached. It maintains a low and high range for possible guesses and updates these values based on feedback from the game. The bot continues to make guesses until it either finds the correct number or exhausts its allowed attempts at which point it returns the number of guesses made or None if unsuccessful."""
        
        # [1] Create function variables to keep track of the current low and high range for possible guesses along with a counter to track the number of guesses made by the bot. The low and high values are initialized to the minimum and maximum values defined in the validator module while the guesses counter is initialized to zero.
        
        low = minValue
        high = maxValue
        guesses = 0 
        
        # [2] Initialize the game loop to continue making guesses until the maximum number of attempts is reached or the correct number is guessed.
        
        while guesses < loopStop:
            guess = self.pickGuess(low, high)
            guesses += 1
            outcome = currentGame.validateUserGuess(guess)
            
            # [3] Check the outcome of the guess and update the low and high range accordingly. If the guess is correct return the total number of guesses made by the bot. If the guess is too low update the low range to be one more than the current guess to narrow down the search space. If the guess is too high update the high range to be one less than the current guess to narrow down the search space.
            
            if outcome == correct:
                return guesses
            elif outcome == tooLow:
                low = guess + 1
            elif outcome == tooHigh:
                high = guess - 1
        
        # [4] If the bot exhausts its allowed attempts without guessing the correct number return None to indicate that it was unsuccessful.
        
        return None

# The randomBot class which implements a bot that makes random guesses within the valid range defined by the minimum and maximum values. The bot does not use any specific strategy to narrow down its guesses but instead relies on randomness to find the correct number. It continues to make random guesses until it either finds the correct number or exhausts its allowed attempts.

class randomBot:
    
    """This class implements a bot that makes random guesses within the valid range defined by the minimum and maximum values. The bot does not use any specific strategy to narrow down its guesses but instead relies on randomness to find the correct number. It continues to make random guesses until it either finds the correct number or exhausts its allowed attempts."""
    
    # This function picks a random guess within the current low and high range. It uses the random module to generate a random integer between the specified low and high values [1]. This approach allows the bot to make unpredictable guesses without any specific strategy relying only on chance to find the correct number.
    
    def pickGuess(self, low, high):
        
        """This function picks a random guess within the current low and high range. It uses the random module to generate a random integer between the specified low and high values. This approach allows the bot to make unpredictable guesses without any specific strategy relying only on chance to find the correct number."""
        
        # [1] Generate a random integer between the low and high values and return it as the bot's guess. This is done using the randint function from the random module which ensures that each guess is unpredictable and falls within the valid range of possible numbers.
        
        return random.randint(low, high)

    # This function plays the game using random guesses until the correct number is guessed or the maximum number of attempts is reached. It maintains a low and high range for possible guesses [1]. The bot continues to make random guesses [2] until it either finds the correct number or exhausts its allowed attempts [3] at which point it returns the number of guesses made or None if unsuccessful [4].

    def play(self, currentGame):
        
        """This function plays the game using random guesses until the correct number is guessed or the maximum number of attempts is reached. It maintains a low and high range for possible guesses. The bot continues to make random guesses until it either finds the correct number or exhausts its allowed attempts at which point it returns the number of guesses made or None if unsuccessful."""
        
        # [1] Create function variables to keep track of the current low and high range for possible guesses along with a counter to track the number of guesses made by the bot. The low and high values are initialized to the minimum and maximum values defined in the validator module while the guesses counter is initialized to zero.
        
        low = minValue
        high = maxValue
        guesses = 0 
        
        # [2] Initialize the game loop to continue making guesses until the maximum number of attempts is reached or the correct number is guessed.
        
        while guesses < loopStop:
            guess = self.pickGuess(low, high)
            guesses += 1
            outcome = currentGame.validateUserGuess(guess)
            
            # [3] Check the outcome of the guess and update the low and high range accordingly. If the guess is correct return the total number of guesses made by the bot. If the guess is too low guess again without changing the low range. If the guess is too high guess again without changing the high range. This approach allows the bot to continue making random guesses within the valid range until it either finds the correct number or exhausts its allowed attempts.
            
            if outcome == correct:
                return guesses
        
        # [4] If the bot exhausts its allowed attempts without guessing the correct number return None to indicate that it was unsuccessful.
        
        return None
