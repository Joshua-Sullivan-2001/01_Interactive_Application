# test_bot.py: tests the bot's guessing logic and strategy

# This test module is designed to test the guessing logic and strategy of the binaryBot and randomBot classes as well as to compare their performance over many games. It includes tests for the pickGuess method, the play method and the summarizeResults function.

# TODO: add Doxygen-style comments to this module "test_bot.py".
# TODO: use pytest.mark.parametrize for the loops over secret numbers so each secret is reported as its own test when one fails.
# TODO: mark the long simulation comparison test with a custom @pytest.mark.slow marker so quick test runs can skip it.
# TODO: add tests for each new bot strategy (linear, hybrid, truly random and learning bots) once they are added to bot.py.
# TODO: add a test that randomBot gives the same guesses when given the same seed once it accepts its own random.Random instance.
# TODO: add a test that the bots use the range from the Game once the range is configurable.
# TODO: add a terminal report of the bot test results, including the number of games, the average turns for each bot and the spread of turns for each bot.
# TODO: add charts of the bot test results, such as bar charts comparing bots and histograms of turns taken.
# TODO: let users choose the number of games, the range of secret numbers and the bots to test using pytest command-line options defined in conftest.py.
# TODO: add a menu option or --test argument that runs the whole pytest suite from inside the game.

# Import the necessary classes and functions from the engine module to test the bot's guessing logic and strategy. Import the binaryBot and randomBot classes and the loopStop constant [1], the Game class and the tooLow and tooHigh constants [2], the runSimulation and summarizeResults functions [3] and the minValue and maxValue constants [4].

from engine.bot import binaryBot, randomBot, loopStop # [1]
from engine.game import Game, tooLow, tooHigh # [2]
from engine.simulation import runSimulation, summarizeResults # [3]
from engine.validator import minValue, maxValue # [4]

# The recordingGame class is a subclass of the Game class that records the guesses made by the bot during the game. It overrides the validateUserGuess method to append each guess to a list of guesses before calling the parent class's method to judge it.

class recordingGame(Game):
    
    """A subclass of Game that records the guesses made by the bot."""
    
    # This function initializes the recordingGame with a secret number and an empty list of guesses. It calls the parent class's constructor to initialize the secret number and other attributes and initializes an empty list to store the guesses made by the bot during the game [1].
    
    def __init__(self, secretNumber = None):
        
        """Initializes the recordingGame with a secret number and an empty list of guesses."""
        
        # [1] Call the class Game constructor to initialize the secret number and other attributes. Initialize an empty list to store the guesses made by the bot during the game.
        
        super().__init__(secretNumber) 
        self.guessList = []

    # This function overrides the validateUserGuess method to record the guess made by the bot before calling the parent class's method to judge it. It appends the user's guess to the guessList and then calls the parent class's validateUserGuess method to determine if the guess is too low, too high or correct [1].

    def validateUserGuess(self, userGuess):
        
        """Records the guess and then calls the parent class's method to judge it."""
        
        # [1] Append the user's guess to the guessList to keep track of all guesses made during the game. Call the parent class's validateUserGuess method to determine if the guess is too low, too high or correct.
        
        self.guessList.append(userGuess)
        return super().validateUserGuess(userGuess)

# The neverCorrectGame class is a subclass of the Game class that always returns too low for any guess made by the bot. It overrides the validateUserGuess method to always return tooLow simulating a game where the bot can never finish regardless of the guess made. It also increments the turns counter to keep track of how many guesses have been made even though the bot will never guess correctly.

class neverCorrectGame(Game):

    """A subclass of Game that always returns too low for any guess simulating a game where the bot can never finish."""

    # This function overrides the validateUserGuess method so every guess is judged as too low. It adds one to the turns counter so the guesses are still counted [1] and then always returns tooLow so the bot can never finish [2].

    def validateUserGuess(self, userGuess):

        """Always returns too low simulating a game where the bot can never finish."""

        # [1] Increment the turns counter to keep track of how many guesses have been made even though the bot will never guess correctly.

        self.turns += 1

        # [2] Always return tooLow no matter what the guess was so the bot can never find the number.

        return tooLow

# The TestBinaryBot class holds the tests for the binaryBot class. It checks that the bot picks the middle of the range, finds every number in 7 guesses or fewer, counts its guesses the same way as the game, keeps its guesses inside the range and stops at the loop limit.

class TestBinaryBot:

    """Tests for the binaryBot class."""

    # This test checks that pickGuess returns the middle of the range. It checks the middle of 1 to 100 is 50 and the middle of 1 to 49 is 25 [1] and that when only one number is left the guess is that number [2].

    def testPickGuessIsTheMiddle(self):

        """Test that the pickGuess method returns the middle of the range."""

        # [1] Check that pickGuess returns 50 for the range 1 to 100 and 25 for the range 1 to 49 because those are the middle numbers.

        assert binaryBot().pickGuess(1, 100) == 50, "The middle of 1 to 100 is 50."
        assert binaryBot().pickGuess(1, 49) == 25, "The middle of 1 to 49 is 25."

        # [2] Check that pickGuess returns 7 for the range 7 to 7 because it is the only number left.

        assert binaryBot().pickGuess(7, 7) == 7, "With one number left the guess is that number."

    # This test checks that the binaryBot can find every number from 1 to 100 in 7 guesses or fewer. It loops through every number in the range [1], plays a game with each one as the secret number [2] and checks the bot found the number in 7 guesses or fewer [3].

    def testFindsEveryNumberInSevenGuessesOrFewer(self):

        """Test that the binaryBot can find any number from 1 to 100 in at most 7 guesses."""

        # [1] Loop through every number from minValue to maxValue. One is added to maxValue because range stops one before the end number.

        for secret in range(minValue, maxValue + 1):

            # [2] Play a game with the binaryBot using the current number as the secret number and store how many guesses it took.

            guesses = binaryBot().play(Game(secretNumber = secret))

            # [3] Check the bot found the number so guesses is not None and that it took 7 guesses or fewer. 7 is the most a binary search should ever need for 100 numbers because halving 100 seven times gets down to one number.

            assert guesses is not None, f"The bot should find {secret}."
            assert guesses <= 7, f"The bot took {guesses} guesses for {secret}."

    # This test checks that the number of guesses the binaryBot returns matches the number of turns the game counted. It creates a game [1], lets the bot play it [2] and checks the two counts match and the game is finished [3].

    def testGuessCountMatchesTheGameTurns(self):

        """Test that the number of guesses returned by the binaryBot matches the number of turns counted by the Game."""

        # [1] Create a game with a secret number of 37.

        currentGame = Game(secretNumber = 37)

        # [2] Play the game with the binaryBot and store how many guesses it took.

        guesses = binaryBot().play(currentGame)

        # [3] Check the number of guesses from the bot is the same as the number of turns counted by the game and that the game is finished.

        assert guesses == currentGame.turns, "The bot and the game should count the same turns."
        assert currentGame.finished == True, "The game should be finished."

    # This test checks that every guess the binaryBot makes is inside the range of 1 to 100. It loops through a few secret numbers [1], plays a recordingGame with each one so every guess is saved [2] and checks each saved guess is inside the range [3].

    def testGuessesStayInsideTheRange(self):

        """Test that every guess made by the binaryBot is within the valid range of 1 to 100."""

        # [1] Loop through the secret numbers 1, 50 and 100. These cover the lowest number, the middle and the highest number.

        for secret in (1, 50, 100):

            # [2] Create a recordingGame with the current secret number and let the binaryBot play it so every guess is saved in the guessList.

            currentGame = recordingGame(secret)
            binaryBot().play(currentGame)

            # [3] Loop through each saved guess and check it is from minValue to maxValue.

            for guess in currentGame.guessList:
                assert minValue <= guess <= maxValue, f"{guess} is outside the range."

    # This test checks that the binaryBot gives up after loopStop guesses if it can never find the number. It creates a neverCorrectGame where every guess is too low [1] and checks the bot returns None [2] and stopped at exactly loopStop turns [3].

    def testStopsAtTheLoopLimit(self):

        """Test that the binaryBot stops after loopStop guesses if it never finds the correct number."""

        # [1] Create a neverCorrectGame with a secret number of 50. Every guess will be judged as too low so the bot can never win.

        currentGame = neverCorrectGame(secretNumber = 50)

        # [2] Let the binaryBot play the game and check it returns None to show it gave up.

        assert binaryBot().play(currentGame) is None, "The bot should give up and return None."

        # [3] Check the game counted exactly loopStop turns which shows the bot stopped at the loop limit.

        assert currentGame.turns == loopStop, "The bot should stop at the loop limit."

# The TestRandomBot class holds the tests for the randomBot class. It checks that every random guess stays inside the range it is given and that the bot either finds the number or gives up cleanly.

class TestRandomBot:

    """Tests for the randomBot class."""

    # This test checks that every random guess is inside the range given to the randomBot. It creates a randomBot [1] and loops 500 times [2] picking a random guess between 20 and 30 and checking it is inside that range [3].

    def testPickGuessIsInsideTheRange(self):

        """Test that every random guess made by the randomBot is within the valid range provided to it."""

        # [1] Create a randomBot to test.

        bot = randomBot()

        # [2] Loop 500 times because the guesses are random and one guess on its own would not prove much.

        for _ in range(500):

            # [3] Pick a random guess between 20 and 30 and check it is from 20 to 30.

            guess = bot.pickGuess(20, 30)
            assert 20 <= guess <= 30, f"{guess} is outside 20 to 30."

    # This test checks that the randomBot either finds the secret number or gives up cleanly. It loops through a few secret numbers [1], plays a game with each one [2] and checks the result is either None or a number of guesses from 1 to loopStop [3].

    def testFindsTheNumberOrGivesUpCleanly(self):

        """Test that the randomBot either finds the secret number or gives up cleanly after loopStop guesses."""

        # [1] Loop through the secret numbers 1, 50 and 100.

        for secret in (1, 50, 100):

            # [2] Play a game with the randomBot using the current secret number and store how many guesses it took or None if it gave up.

            guesses = randomBot().play(Game(secretNumber = secret))

            # [3] Check the result is None if the bot gave up or a number from 1 to loopStop if it found the number.

            assert guesses is None or 1 <= guesses <= loopStop, "The result should be None or from 1 to loopStop."

# The TestBotComparison class holds the tests that compare the binaryBot with the randomBot over many games and the test for the summarizeResults function.

class TestBotComparison:

    """Tests that compares the performance of the binaryBot and randomBot over many games."""

    # This test checks that the binaryBot needs fewer guesses on average than the randomBot. It runs 300 games with each bot [1] and works out the average number of guesses for each one [2]. It then checks the binaryBot average is lower and the binaryBot never needed more than 7 guesses [3].

    def testBinaryBotBeatsRandomBotOnAverage(self):

        """Test that the binaryBot needs fewer guesses on average than the randomBot over many games."""

        # [1] Run a simulation of 300 games with the binaryBot and 300 games with the randomBot using a seed of 1 and store the results of each.

        binaryResults = runSimulation(binaryBot, 300, 1)
        randomResults = runSimulation(randomBot, 300, 1)

        # [2] Use summarizeResults to work out the average number of guesses for each bot. The average is the third value returned so index [2] is used to get it.

        binaryAverage = summarizeResults(binaryResults)[2]
        randomAverage = summarizeResults(randomResults)[2]

        # [3] Check the binaryBot average is lower than the randomBot average because binary search should be better. Also check the most guesses the binaryBot needed is 7 or fewer using index [1] which is the most guesses value returned by summarizeResults.

        assert binaryAverage < randomAverage, "Binary search should be better on average."
        assert summarizeResults(binaryResults)[1] <= 7, "The binary bot should never need more than 7 guesses."

    # This test checks that summarizeResults returns the fewest, most and average guesses for a list of results [1] and returns zeros for an empty list [2].

    def testSummarizeResults(self):

        """Test that the summarizeResults function correctly summarizes a list of results by returning the minimum, maximum and average values."""

        # [1] Check that summarizing the list 4, 2, 6 gives 2 as the fewest, 6 as the most and 4.0 as the average.

        assert summarizeResults([4, 2, 6]) == (2, 6, 4.0), "The summary should be 2 and 6 and 4.0."

        # [2] Check that summarizing an empty list gives zeros for all three values instead of crashing.

        assert summarizeResults([]) == (0, 0, 0.0), "An empty list should give zeros."
