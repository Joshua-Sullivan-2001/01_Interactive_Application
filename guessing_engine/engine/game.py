# game.py: judges player guesses against a secret number and runs one round

# This module script is responsible for managing the game logic of a number guessing game. It defines a Game class that holds the secret number, validates player guesses and manages the game state. The Game class can be used to play a full round of the game, providing feedback to the player on their guesses and tracking the number of attempts made.

# Import random module to generate a secret number and the validator functions from the validator module

import random
from engine.validator import minValue, maxValue, validateGuess

# Global variables for the game. tooLow displays a message when a guess is too low[1], tooHigh displays a message when a guess is too high[2] and correct displays a message when a guess is correct[3].

tooLow = "Too low!" # [1]
tooHigh = "Too high!" # [2]
correct = "Correct!" # [3]

# The Game class that holds the secret number and the rules of the game. It can validate guesses and run a full round of the game.

class Game:
    
    """The game class holds the secret number and the rules. It can validate guesses and run a full round of the game."""

    # This function initializes the game class with a secret number and an attempt limit. If not provided it generates a random secret number and allows unlimited attempts [1]. It then initializes the number of turns taken and the finished status of the game [2].

    def __init__(self, secretNumber = None, attemptLimit = None):
        
        """Sets the secret number and attempt limit for the game."""
    
        # [1] Initialize the game with a secret number and an attempt limit.
    
        if secretNumber is not None: 
            self.secretNumber = secretNumber
        else:
            self.secretNumber = random.randint(minValue, maxValue)
        
        # [2] Initialize the number of turns taken and the finished status of the game.
        
        self.turns = 0
        self.finished = False 
        self.attemptLimit = attemptLimit
    
    # This function increments the number of turns taken by the player [1] and compares a valid guess with the secret number returning a message indicating if it is too low, too high or correct. If the guess is correct it sets the finished status of the game to True [2].
    
    def validateUserGuess(self, userGuess):
        
        """Compares a valid guess with the secret number and returns a message saying if it is too low, too high or correct."""
    
        # [1] Increment the number of turns taken by the player.
    
        self.turns += 1
    
        # [2] Compare the user's guess with the secret number and return the appropriate message.
    
        if userGuess < self.secretNumber:
            return tooLow
        elif userGuess > self.secretNumber:
            return tooHigh
        else:
            self.finished = True
            return correct
    
    # This function checks if the player has reached the attempt limit and returns True if they have or False if they have not. If there is no attempt limit set it returns False indicating that the player can never run out of attempts [1].
    
    def attemptLimitReached(self):
        
        """Checks if the player has reached the attempt limit."""
    
        # [1] Check if the attempt limit has been reached and return True or False accordingly.
    
        if self.attemptLimit is None:
            return False
        elif self.turns >= self.attemptLimit:
            return True
        else:
            return False
    
    # This function plays one full round of the game by asking for guesses until the number is found [1]. It returns the number of turns taken or None if the player quit or ran out of attempts [2]. It then checks if the validation check is okay and provides feedback to the player accordingly [3]. If the player has guessed the number correctly [4] it shows a win message with the number of turns taken and returns the number of turns [6]. If the attempt limit has been reached it shows a message that reveals the secret number and returns None [5].
    
    def playRound(self, screen):
        
        """Plays one full round by asking for guesses until the number is found. It returns the turns taken or None if the player quit or ran out of attempts."""
    
        # [1] Loop until the secret number is found or the player quits or runs out of attempts.
    
        while self.finished == False:
            rawText = screen.getGuess()
        
        # [2] Check if the user wants to quit or has run out of attempts. Otherwise validate the guess and provide feedback.
        
            if rawText is None:
                return None
        
            check = validateGuess(rawText)
        
        # [3] Check if the validation check is okay. If not show an error message and ask for another guess. If it is okay compare the valid number with the secret number.
        
            if check.ok == False:
                screen.showError(check.message)
                continue
        
            outcome = self.validateUserGuess(check.value)
        
        # [4] If the outcome is correct break the loop. Otherwise show a hint and check if the attempt limit has been reached.
        
            if outcome == correct:
                break
        
            screen.showHint(outcome)
        
        # [5] If the attempt limit has been reached show a message that reveals the secret number and return None because there is no win and so no score.
        
            if self.attemptLimitReached():
                screen.showMessage(f"Attempt limit reached. The secret number was {self.secretNumber}.")
                return None
        
        # [6] Finally if the player has guessed the number correctly show a win message with the number of turns taken and return the number of turns.
        
        screen.showWin(self.turns)
        return self.turns
