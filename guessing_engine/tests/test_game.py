# test_game.py: tests the game logic and flow

# This test module is designed to test the Game class from the game module. It checks that guesses are judged as too low, too high or correct, that turns are counted, that the random secret number stays in range and that the attempt limit works. It also uses a fake display to play full rounds and check that bad input, hints, wins, quitting and running out of attempts are all handled correctly.

# TODO: add Doxygen-style comments to this module "test_game.py".
# TODO: move fakeDisplay into a tests/conftest.py fixture so other test modules, such as a future test_main.py, can use it.
# TODO: add a test that a guess made after the game is finished is not counted once validateUserGuess guards against it.
# TODO: add tests for repeated guesses, in-round commands such as "quit", time limits and the number of attempts left once those features are added.
# TODO: add a seeded test checking that Game can pick both the lowest and the highest secret number, not only numbers inside the range.
# TODO: add tests for a custom secret number range once Game accepts minimum and maximum values.

# Import the Display base class that the fake display will build on [1] and the Game class and the hint message constants from the game module [2].

from engine.display import Display # [1]
from engine.game import Game, tooLow, tooHigh, correct # [2]

# The fakeDisplay class is a child class of Display that pretends to be the screen during the tests. Instead of asking a real player for input it hands out a list of scripted answers and instead of printing messages it remembers them in lists so the tests can check what would have been shown.

class fakeDisplay(Display):

    """A fake display for testing the game logic. It takes a list of answers to give when asked for a guess and remembers any messages it was asked to show."""

    # This function sets up the fake display with a list of scripted answers [1] and an empty list for each kind of message it can be asked to show [2].

    def __init__(self, answers):

        """Creates the fake display with a list of typed answers."""

        # [1] Store the list of scripted answers that will be handed out when the game asks for a guess.

        self.answers = answers

        # [2] Create empty lists to remember the error messages, the hint messages, the turn counts from win messages and any other messages that the game asks the display to show.

        self.errors = []
        self.hints = []
        self.wins = []
        self.messages = []

    # This function hands out the next scripted answer. If there are no answers left it returns None to act like the player quitting [1]. Otherwise it removes and returns the first answer in the list [2].

    def getGuess(self):

        """Returns the next scripted answer or None when there are none left."""

        # [1] If there are no answers left in the list return None because None means the player quit.

        if len(self.answers) == 0:
            return None

        # [2] Use pop(0) to remove the first answer from the list and return it.

        return self.answers.pop(0)

    # This function remembers an error message the game asked to show by adding it to the errors list [1].

    def showError(self, errorMessage):

        """Remembers an error message."""

        # [1] Append the error message to the errors list.

        self.errors.append(errorMessage)

    # This function remembers a hint message the game asked to show by adding it to the hints list [1].

    def showHint(self, hintMessage):

        """Remembers a hint message."""

        # [1] Append the hint message to the hints list.

        self.hints.append(hintMessage)

    # This function remembers the number of turns from a win message by adding it to the wins list [1].

    def showWin(self, turns):

        """Remembers the turns shown in a win message."""

        # [1] Append the number of turns to the wins list.

        self.wins.append(turns)

    # This function remembers any other message the game asked to show by adding it to the messages list [1].

    def showMessage(self, message):

        """Remembers any other message."""

        # [1] Append the message to the messages list.

        self.messages.append(message)

# The TestGame class holds the tests for the Game class. The class name must start with Test so pytest can find it and run the tests inside.

class TestGame:

    """Tests for the game class."""

    # This test checks that a guess below the secret number is judged as too low. It creates a game with a secret number of 50 [1] and checks that a guess of 30 is too low [2].

    def testLowGuess(self):

        """Tests the game logic for a low guess."""

        # [1] Create a game with a secret number of 50 and an attempt limit of 5.

        testGame = Game(secretNumber=50, attemptLimit=5)

        # [2] Check that a guess of 30 is too low because 30 is below 50.

        assert testGame.validateUserGuess(30) == tooLow, "A guess of 30 should be too low"

    # This test checks that a guess above the secret number is judged as too high. It creates a game with a secret number of 50 [1] and checks that a guess of 70 is too high [2].

    def testHighGuess(self):

        """Tests the game logic for a high guess."""

        # [1] Create a game with a secret number of 50 and an attempt limit of 5.

        testGame = Game(secretNumber=50, attemptLimit=5)

        # [2] Check that a guess of 70 is too high because 70 is above 50.

        assert testGame.validateUserGuess(70) == tooHigh, "A guess of 70 should be too high"

    # This test checks that guessing the secret number is judged as correct and finishes the game. It creates a game with a secret number of 50 [1] and checks that a guess of 50 is correct and the game is marked as finished [2].

    def testCorrectGuessAndFinish(self):

        """Tests the game logic for a correct guess and finishing the game."""

        # [1] Create a game with a secret number of 50 and an attempt limit of 5.

        testGame = Game(secretNumber=50, attemptLimit=5)

        # [2] Check that a guess of 50 is correct and that the finished status of the game is now True because the game is over.

        assert testGame.validateUserGuess(50) == correct, "A guess of 50 should be correct"
        assert testGame.finished == True, "The game should be finished after a correct guess"

    # This test checks that the number of turns goes up by one for each guess. It creates a game [1], makes one guess and checks one turn was used [2] then makes a second guess and checks two turns were used [3].

    def testTurnsIncrement(self):

        """Tests that the turns go up by one for each guess."""

        # [1] Create a game with a secret number of 50 and an attempt limit of 5.

        testGame = Game(secretNumber=50, attemptLimit=5)

        # [2] Make a guess of 30 and check that one turn has been used.

        testGame.validateUserGuess(30)
        assert testGame.turns == 1, "One guess should use one turn"

        # [3] Make a guess of 40 and check that two turns have now been used.

        testGame.validateUserGuess(40)
        assert testGame.turns == 2, "Two guesses should use two turns"

    # This test checks that a random secret number is always from 1 to 100. Because the secret is random it creates many games [1] and checks the secret number of each one is inside the range [2].

    def testRandomSecretIsInRange(self):

        """Tests that a random secret is always from 1 to 100."""

        # [1] Loop 800 times creating a new game with a random secret number each time. Many games are made because one random number on its own would not prove much.

        for _ in range(800):
            testGame = Game()

            # [2] Check that the secret number of the game is from 1 to 100.

            assert 1 <= testGame.secretNumber <= 100, "The secret number should be from 1 to 100"

    # This test checks that the attempt limit is reached after the right number of turns. It creates a game that allows only two guesses [1], makes one guess and checks the limit is not reached yet [2] then makes a second guess and checks the limit is now reached [3].

    def testAttemptLimitReached(self):

        """Tests that the attempt limit is reached after the right number of turns."""

        # [1] Create a game with a secret number of 50 that allows only two guesses.

        testGame = Game(secretNumber=50, attemptLimit=2)

        # [2] Make the first guess and check the attempt limit has not been reached because one guess is left.

        testGame.validateUserGuess(30)
        assert testGame.attemptLimitReached() == False, "One guess is left so the limit is not reached"

        # [3] Make the second guess and check the attempt limit has been reached because no guesses are left.

        testGame.validateUserGuess(40)
        assert testGame.attemptLimitReached() == True, "No guesses are left so the limit is reached"

    # This test checks that an attempt limit of None means the player can never run out of attempts. It creates a game with no attempt limit [1], makes many wrong guesses [2] and checks the limit is still not reached [3].

    def testNoAttemptLimitNeverRunsOut(self):

        """Tests that None means unlimited attempts."""

        # [1] Create a game with a secret number of 50 and no attempt limit.

        testGame = Game(secretNumber=50)

        # [2] Loop 500 times making a wrong guess of 1 every time.

        for _ in range(500):
            testGame.validateUserGuess(1)

        # [3] Check the attempt limit has still not been reached because with no limit the player never runs out.

        assert testGame.attemptLimitReached() == False, "With no limit the player never runs out"

    # This test checks that bad input is explained to the player and does not use up a turn. It creates a fake display with two bad answers and one good answer [1], creates a game [2] and plays the round [3]. It then checks only the good guess counted as a turn and two errors were shown [4].

    def testRoundIgnoresInvalidInput(self):

        """Tests that bad input is explained and does not use a turn."""

        # [1] Create a fake display with the answers "abc" and "" which are both bad followed by "50" which is the right answer.

        screen = fakeDisplay(["abc", "", "50"])

        # [2] Create a game with a secret number of 50.

        testGame = Game(secretNumber=50)

        # [3] Play the round using the fake display and store the number of turns taken.

        turns = testGame.playRound(screen)

        # [4] Check that only one turn was used because only the good guess should count and that two error messages were shown for the two bad answers.

        assert turns == 1, "Only the good guess should count as a turn"
        assert len(screen.errors) == 2, "Two errors should have been shown"

    # This test checks that hints are shown in the right order and the win message is shown once. It creates a fake display with a low guess, a high guess and the right guess [1], creates a game [2] and plays the round [3]. It then checks three turns were used, the hints were shown in order and the win was shown once [4].

    def testRoundShowsHintsAndWin(self):

        """Tests that hints are shown in order and the win is shown once."""

        # [1] Create a fake display with the answers "10" which is too low, "90" which is too high and "50" which is correct.

        screen = fakeDisplay(["10", "90", "50"])

        # [2] Create a game with a secret number of 50.

        testGame = Game(secretNumber=50)

        # [3] Play the round using the fake display and store the number of turns taken.

        turns = testGame.playRound(screen)

        # [4] Check that three turns were used, that the hints were too low then too high in that order and that the win message was shown once with 3 turns.

        assert turns == 3, "Three guesses should give three turns"
        assert screen.hints == [tooLow, tooHigh], "The hints should be shown in order"
        assert screen.wins == [3], "The win should be shown once with 3 turns"

    # This test checks that the round returns None when the player quits. It creates a game [1] and plays the round with a fake display that has no answers which acts like the player quitting straight away [2].

    def testQuitReturnsNone(self):

        """Tests that the round returns None when the player quits."""

        # [1] Create a game with a secret number of 50.

        testGame = Game(secretNumber=50)

        # [2] Play the round with a fake display that has an empty list of answers and check it returns None because no answers means the player quit.

        assert testGame.playRound(fakeDisplay([])) is None, "No answers means the player quit"

    # This test checks that the round ends with no score when the player runs out of attempts. It creates a fake display with plenty of wrong answers [1] and a game that allows only two guesses [2]. It then checks the round ends early with no score [3] and that one message was shown that reveals the secret number [4].

    def testAttemptLimitEndsRound(self):

        """Tests that the round ends with no score when the attempts run out."""

        # [1] Create a fake display with the wrong answers "1", "2" and "3".

        screen = fakeDisplay(["1", "2", "3"])

        # [2] Create a game with a secret number of 50 that allows only two guesses.

        testGame = Game(secretNumber=50, attemptLimit=2)

        # [3] Play the round and check it returns None because the round should end early with no score.

        assert testGame.playRound(screen) is None, "The round should end early with no score"

        # [4] Check that one message was shown and that it includes the secret number 50 so the player is told what the number was.

        assert len(screen.messages) == 1, "One message should reveal the secret number"
        assert "50" in screen.messages[0], "The message should include the secret number"

    # This test checks that a correct guess on the last allowed attempt still counts as a win. It creates a fake display with one wrong guess and then the right guess [1], creates a game that allows only two guesses [2] and checks the round is a win with 2 turns [3].

    def testCorrectLastGuessStillWins(self):

        """Tests that a correct guess on the last allowed attempt counts as a win."""

        # [1] Create a fake display with the wrong answer "1" followed by the right answer "50".

        screen = fakeDisplay(["1", "50"])

        # [2] Create a game with a secret number of 50 that allows only two guesses.

        testGame = Game(secretNumber=50, attemptLimit=2)

        # [3] Play the round and check it returns 2 because the correct last guess should still be a win.

        assert testGame.playRound(screen) == 2, "A correct last guess should still win"
