# display.py: handles all text printing and all player input for the game

# This module script is responsible for everything the player sees and types in the guessing game. It defines a Display base class that lists every method a display must have, a basicDisplay class that prints plain text to the console and reads the player's input and a richDisplay class that uses the rich library to add colour to errors, hints and win messages. It also provides a createDisplay function that builds the right display based on the settings in the config file.

# TODO: add Doxygen-style comments to this module "display.py".
# TODO: set up a way to add more display types without changing the game logic, for example a registry dictionary in createDisplay or a plugin system where new display classes register themselves.
# TODO: add a menu command that switches between the basic and rich displays while the game is running by creating a new display object, without restarting the game.
# TODO: make createDisplay fall back to basicDisplay and log a warning when "rich" is asked for but the rich library is not installed. At the moment main.py crashes with an ImportError if use_rich is true and rich is missing.
# TODO: turn Display into an abstract base class using the abc module so a child class that forgets a method raises an error instead of silently doing nothing. Make sure fakeDisplay in test_game.py fills in every method first.
# TODO: build guessPrompt from minValue and maxValue in validator.py and menuPrompt from the number of menu options instead of hard-coding "1 and 100" and "1 to 7".
# TODO: move all text shown to the player into a separate messages file so it can be translated and changed without editing the code.
# TODO: show the leaderboard with column headers and a date column, and make sure long initials cannot break the column layout.
# TODO: use rich Table for the leaderboard, rich Panel for the menu and rich Prompt for input in richDisplay.
# TODO: add an option to clear the screen between menus so the terminal does not fill up.
# TODO: respect the NO_COLOR environment variable and add a high contrast or screen reader friendly mode for accessibility.
# TODO: look into a more advanced input library that handles arrow keys, tab completion and input history.
# TODO: add tests/test_display.py with tests for basicDisplay, richDisplay and createDisplay, for example using the pytest capsys and monkeypatch fixtures.

# Global variables for the text shown to the player. guessPrompt [1] asks for a guess, menuPrompt [2] asks for a menu choice, initialsPrompt [3] asks for the player's initials, winMessage [4] is shown when the player guesses the number, thankYouMessage [5] is shown when the player leaves the game and emptyLeaderboardMessage [6] is shown when there are no scores on the leaderboard yet.

guessPrompt = "Please enter your guess (a whole number between 1 and 100): " # [1]
menuPrompt = "Please enter your choice (1 to 7): " # [2]
initialsPrompt = "Please enter your initials (up to 3 letters): " # [3]
winMessage = "Congratulations! You've guessed the correct number in {turns} turns!" # [4]
thankYouMessage = "Thank you for playing! Goodbye!" # [5]
emptyLeaderboardMessage = "The leaderboard is currently empty. Be the first to set a record!" # [6]

# Global variables for the width of each leaderboard column. rankWidth [1] sets the width of the rank column, initialsWidth [2] sets the width of the initials column and turnsWidth [3] sets the width of the turns column. These keep the leaderboard lined up neatly when it is printed.

rankWidth = 6 # [1]
initialsWidth = 10 # [2]
turnsWidth = 6 # [3]

# The Display class is the base class that lists every method a display must have for showing text and getting input from the player. Each method is left empty on purpose so the child classes can fill them in with their own way of showing text such as plain console text or rich formatting.

class Display:

    """Base class to handle all methods related to displaying text and getting user input for the game."""

    # This function will show the main menu with the given options. It is left empty because the child classes fill it in [1].

    def showMenu(self, options):
        """Displays the main menu with the given options."""

        # [1] Do nothing here because the child classes fill in this method and all the other methods in this class. This allows different ways of formatting the text such as rich formatting to be added without changing the game logic.

        pass

    # This function will show a message to the player. It is left empty because the child classes fill it in [1].

    def showMessage(self, message):
        """Displays a message to the user."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

    # This function will show an error message to the player. It is left empty because the child classes fill it in [1].

    def showError(self, errorMessage):
        """Displays an error message to the user."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

    # This function will show a hint message to the player. It is left empty because the child classes fill it in [1].

    def showHint(self, hintMessage):
        """Displays a hint message to the user."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

    # This function will show a win message with the number of turns taken. It is left empty because the child classes fill it in [1].

    def showWin(self, turns):
        """Displays a win message to the user with the number of turns taken."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

    # This function will show a thank you message to the player. It is left empty because the child classes fill it in [1].

    def showThankYou(self):
        """Displays a thank you message to the user."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

    # This function will show the leaderboard with the given records and title. It is left empty because the child classes fill it in [1].

    def showLeaderboard(self, leaderboard, title):
        """Displays the leaderboard with the given records."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

    # This function will ask the player for a guess and return it. It is left empty because the child classes fill it in [1].

    def getGuess(self):
        """Prompts the user to enter their guess and returns it."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

    # This function will ask the player to pick a menu option and return their choice. It is left empty because the child classes fill it in [1].

    def getMenuChoice(self):
        """Prompts the user to select a menu option and returns their choice."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

    # This function will ask the player for their initials and return them. It is left empty because the child classes fill it in [1].

    def getInitials(self):
        """Prompts the user to enter their initials and returns them."""

        # [1] Do nothing here because the child classes fill in this method.

        pass

# The basicDisplay class is a child class of Display that fills in every method using the inbuilt print and input functions. It shows plain text in the console with no extra formatting.

class basicDisplay(Display):

    """The basic inbuilt text formatting that will hold the child class methods for the display class. This class will be used to display text in the console without any additional formatting than the inbuilt formatting."""

    # This function shows the main menu by printing each option with a number in front of it. It starts a counter at 1 [1] then loops through each option printing the number and the label before adding one to the counter for the next option [2].

    def showMenu(self, options):

        """Displays the main menu with the given options."""

        # [1] Start a counter at 1 so the first menu option is numbered 1.

        number = 1

        # [2] Loop through each option label in the options list. Print the option number followed by the label and then add one to the counter so the next option gets the next number.

        for label in options:
            print(f"{number}. {label}")
            number += 1

    # This function shows a message to the player by printing it to the console [1].

    def showMessage(self, message):

        """Displays a message to the user."""

        # [1] Print the message to the console exactly as it was given.

        print(message)

    # This function shows an error message to the player by printing it to the console with "Error:" in front of it [1].

    def showError(self, errorMessage):

        """Displays an error message to the user."""

        # [1] Print the error message to the console with an "Error:" prefix so the player knows something went wrong.

        print(f"Error: {errorMessage}")

    # This function shows a hint message to the player by printing it to the console with "Hint:" in front of it [1].

    def showHint(self, hintMessage):

        """Displays a hint message to the user."""

        # [1] Print the hint message to the console with a "Hint:" prefix so the player knows if their guess was too high or too low.

        print(f"Hint: {hintMessage}")

    # This function shows the win message with the number of turns the player took [1].

    def showWin(self, turns):

        """Displays a win message to the user with the number of turns taken."""

        # [1] Fill in the number of turns in the winMessage global variable using the format method and print it to the console.

        print(winMessage.format(turns=turns))

    # This function shows the thank you message when the player leaves the game [1].

    def showThankYou(self):

        """Displays a thank you message to the user."""

        # [1] Print the thankYouMessage global variable to the console.

        print(thankYouMessage)

    # This function shows the leaderboard with a title and one line for each score. It prints the title as a header [1] then checks if the leaderboard is empty and shows a message if it is [2]. Otherwise it starts a rank counter [3] and loops through each entry building a line from the rank, initials and turns padded to the column widths before printing it and adding one to the rank [4].

    def showLeaderboard(self, leaderboard, title):

        """Displays the leaderboard with the given records."""

        # [1] Print the title of the leaderboard as a header so the player knows which leaderboard they are looking at.

        print(f"--- {title} ---")

        # [2] Check if the leaderboard is empty. If it is print the emptyLeaderboardMessage and return early because there are no scores to show.

        if len(leaderboard) == 0:
            print(emptyLeaderboardMessage)
            return

        # [3] Start the rank counter at 1 so the best score is ranked first.

        rank = 1

        # [4] Loop through each entry in the leaderboard. Build a line from the rank, the initials and the number of turns using ljust to pad each one to its column width so the columns line up. Print the line and then add one to the rank counter for the next entry.

        for entry in leaderboard:
            line = str(rank).ljust(rankWidth)
            line += entry['initials'].ljust(initialsWidth)
            line += str(entry['turns']).ljust(turnsWidth)
            print(line)
            rank += 1

    # This function asks the player for their guess using the ask function and returns what they typed [1].

    def getGuess(self):

        """Prompts the user to enter their guess and returns it."""

        # [1] Ask the player for their guess using the guessPrompt global variable and return the text they typed.

        return self.ask(guessPrompt)

    # This function asks the player to pick a menu option using the ask function and returns what they typed [1].

    def getMenuChoice(self):

        """Prompts the user to select a menu option and returns their choice."""

        # [1] Ask the player for their menu choice using the menuPrompt global variable and return the text they typed.

        return self.ask(menuPrompt)

    # This function asks the player for their initials using the ask function and returns what they typed [1].

    def getInitials(self):

        """Prompts the user to enter their initials and returns them."""

        # [1] Ask the player for their initials using the initialsPrompt global variable and return the text they typed.

        return self.ask(initialsPrompt)

    # This function shows the given prompt and returns what the player typed [1]. If the input is closed or the player presses Ctrl+C it catches the error, prints a message and returns None so the game can stop cleanly instead of crashing [2].

    def ask(self, prompt):

        """Prompts the user with the given prompt and returns their input. Handles EOFError and KeyboardInterrupt exceptions."""

        # [1] Try to show the prompt and return the text the player typed using the inbuilt input function.

        try:
            return input(prompt)

        # [2] If the input is closed (EOFError) or the player presses Ctrl+C (KeyboardInterrupt) print a message to say the input was interrupted and return None to tell the game the player has quit.

        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted. Exiting the game.")
            return None


# Check if the rich library is installed. If the import works set rich_available to True. If it fails with an ImportError set rich_available to False so the program can still run with the basic display.

try:
    from rich.console import Console
    rich_available = True
except ImportError:
    rich_available = False

# The richDisplay class is a child class of basicDisplay that uses the rich library to add colour to errors, hints and win messages. It builds on basicDisplay so the menu, leaderboard and all of the player input still work the same way and only the coloured messages are changed.

class richDisplay(basicDisplay):

    """A display class that uses the 'rich' library for enhanced text formatting in the console. It implements the methods from the Display base class."""

    # This function sets up the richDisplay class. It checks the rich library is installed and raises an ImportError if it is not [1]. It then creates a Console object from the rich library that is used to print the coloured text [2].

    def __init__(self):

        """Initializes the richDisplay class and checks if the 'rich' library is available. If not raises an ImportError."""

        # [1] Check if the rich library is installed. If it is not raise an ImportError with a message telling the player to install it.

        if not rich_available:
            raise ImportError("The 'rich' library is not installed. Please install it to use richDisplay.")

        # [2] Create a Console object from the rich library and store it so the other functions can use it to print coloured text.

        self.console = Console()

    # This function shows an error message to the player in bold red text using the rich library [1].

    def showError(self, errorMessage):

        """Displays an error message to the user using the 'rich' library for enhanced formatting."""

        # [1] Print the error message with an "Error:" prefix in bold red text. The markup setting is turned off so any square brackets in the message are shown as normal text instead of being read as rich formatting.

        self.console.print(f"Error: {errorMessage}", style="bold red", markup=False)

    # This function shows a hint message to the player in yellow text using the rich library [1].

    def showHint(self, hintMessage):

        """Displays a hint message to the user using the 'rich' library for enhanced formatting."""

        # [1] Print the hint message with a "Hint:" prefix in yellow text with markup turned off.

        self.console.print(f"Hint: {hintMessage}", style="yellow", markup=False)

    # This function shows the win message with the number of turns taken in bold green text using the rich library [1].

    def showWin(self, turns):

        """Displays a win message to the user with the number of turns taken using the 'rich' library for enhanced formatting."""

        # [1] Fill in the number of turns in the winMessage global variable and print it in bold green text with markup turned off.

        self.console.print(winMessage.format(turns=turns), style="bold green", markup=False)

# This function creates a display object based on the display type given to it. If the type is "basic" it returns a basicDisplay [1]. If the type is "rich" it returns a richDisplay [2]. If the type is anything else it raises a ValueError because it does not know which display to make [3].

def createDisplay(displayType):

    """Creates a display object based on the specified type."""

    # [1] If the display type is "basic" return a new basicDisplay object.

    if displayType == "basic":
        return basicDisplay()

    # [2] If the display type is "rich" return a new richDisplay object.

    elif displayType == "rich":
        return richDisplay()

    # [3] If the display type is not recognized raise a ValueError with a message naming the unknown display type.

    else:
        raise ValueError(f"Unknown display type: {displayType}")
