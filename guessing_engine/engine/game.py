# game.py: judges player guesses against a secret number and runs one round

# This module script is responsible for managing the game logic of a number guessing game. It defines a Game class that holds the secret number, validates player guesses and manages the game state. The Game class can be used to play a full round of the game, providing feedback to the player on their guesses and tracking the number of attempts made.

# TODO: add Doxygen-style comments to this module "game.py".
# TODO: extract the messages from all the modules into a separate file to make translating and changing them easier without changing the game logic.
# TODO: pass the minimum and maximum values into Game instead of importing the globals from validator.py so each game can have its own range.
# TODO: stop validateUserGuess from counting extra guesses after the game is finished.
# TODO: return a result from playRound that says whether the player won, quit or ran out of attempts instead of None for both quitting and running out, so main.py can log them differently.
# TODO: keep a list of the guesses made in each round so the player can be warned about repeated guesses or guesses already ruled out by a hint, and so the guesses can be shown at the end of the round.
# TODO: show the number of attempts left after each guess when an attempt limit is set.
# TODO: let the player type commands such as "quit", "hint" or "help" during a round instead of having to press Ctrl+C to leave.
# TODO: time each round with time.perf_counter so time can be shown on the leaderboard and used for scoring.
# TODO: add command-line arguments to set the secret number and the attempt limit.
# TODO: add command-line arguments to set the range of the secret number to make the game harder or easier.
# TODO: add command-line arguments to set the number of players so several players can take turns guessing the secret number on one computer.
# TODO: add command-line arguments to set the number of rounds and keep a running score across them.
# TODO: add command-line arguments to set the scoring system, such as scoring by number of attempts or by time taken.
# TODO: add command-line arguments to set the difficulty level using easy, normal and hard presets that change the range and the attempt limit.
# TODO: add command-line arguments to set a time limit for each round.
# TODO: add command-line arguments to set the hint system, such as plain higher or lower hints, warmer or colder hints, or "very close" hints.
# TODO: add a daily challenge where the secret number comes from a seed based on the date so every player gets the same number that day.
# TODO: add audio and visual feedback for correct and incorrect guesses.
# TODO: add a feature to save a game in progress and load it later.
# TODO: add a feature to track player statistics and achievements.
# TODO: add a tutorial mode that explains the rules to new players.
# TODO: add a practice mode where scores are not saved so players can try out guessing strategies.
# TODO: add a feature for players to create and share their own game modes and challenges.
# TODO: add a feature for players to customize the look of the game, such as colours and font style.
# TODO: add a graphical user interface (GUI) as an alternative to the command-line interface.
# TODO: add a web version of the game that can be played in a browser without installing anything.
# TODO: add a mobile version of the game for iOS and Android.
# TODO: add a console version of the game for popular gaming consoles.
# TODO: add online multiplayer so players can compete with others around the world.
# TODO: add cross-platform play so players on different devices can play together.
# TODO: add cloud saving so progress syncs across devices.
# TODO: add online leaderboards and rankings alongside the local leaderboards that already exist.
# TODO: add online tournaments, competitions and community events.
# TODO: add a community forum or social media presence for players to share their experiences.
# TODO: add a feature for players to share their scores and achievements on social media.
# TODO: add support for multiple languages and localization.
# TODO: add accessibility features for players with disabilities.
# TODO: add support for modding and user-made content.
# TODO: add a way for players to send feedback and report bugs from inside the game, for example a menu option that opens the project's issue page.
# TODO: add a beta testing channel so players can try new features before they are released.
# TODO: set up a release process with version numbers and a changelog so updates and new content are released regularly.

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
