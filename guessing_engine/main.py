# main.py: Entry point for the guessing engine application

# This script serves as the main starting point for the guessing engine terminal application. It handles the starting of the game including loading configuration settings, creating display, storage objects and managing the main menu loop for user interaction. The script allows users to play a guessing game, view leaderboards, run simulations with bots and compare sorting algorithms for leaderboard management. It also includes logging functionality to track events and issues encountered during gameplay and configuration loading.

# TODO: add Doxygen-style comments to this module "main.py".
# TODO: stop the Exit Program option (choice 7) from showing the error "Please pick an option from the menu." when the player exits.
# TODO: show an error for invalid menu choices (for example "9", "abc", or "4" when bot mode is off). These currently redraw the menu with no feedback.
# TODO: map each menu choice to its handler with a dictionary so the numbers stay correct when options are added, removed or disabled.
# TODO: catch a missing rich library at startup and fall back to the basic display instead of crashing (see the matching TODO in display.py).
# TODO: show problems found while loading config.json and history.json to the player as well as logging them.
# TODO: catch unexpected errors at the top level, log them with a traceback and show a friendly message instead of a crash.
# TODO: add command-line arguments with argparse such as --config, --rich, --bot, --simulate, --games, --seed and --version.
# TODO: move simulationGames and simulationSeed into config.json, and ask for confirmation before running the 1,000,000 game simulation because it takes a while.
# TODO: show each guess the bot makes in "Watch a Bot Game" and apply the attempt_limit setting to bot games.
# TODO: add menu options to clear the all-time leaderboard (Storage.clearLeaderboardData already exists) and to export it to a file.
# TODO: remove the docstring inside the if __name__ == "__main__" block. It is not attached to anything, so a normal comment is enough.
# TODO: break main.py into smaller modules, for example a menu module for the menu loop and a session module for the human and bot game flows.
# TODO: add tests/test_main.py covering menuOptions, askValidInitials and the menu loop using the fake display from test_game.py.
# TODO: add more detailed error handling and logging for easier debugging.

# This section imports necessary inbuilt modules for date and time handling, file path management and system operations. The datetime [1] module is used to work with date and time objects, the pathlib [2] module provides an object-oriented interface for filesystem paths and the os [3] and sys [4] modules are used for interacting with the operating system and accessing system-specific parameters and functions.

from datetime import datetime # [1]
from pathlib import Path # [2]
import os # [3]
import sys # [4]

# This section imports custom made modules from the engine folder that provide functionality for bot gameplay [1], configuration loading [2], display management [3], game logic [4], leaderboard management [5], simulation running and sorting algorithms [6], sorting [7] and storage [8] functionality. It is divided into bot [1], config [2], display [3], game [4], leaderboard [5], simulation [6], sorting [7] and storage [8] modules. 
# Each module contains specific classes and functions that are used in the main script to implement terminal gameplay, leaderboard management, simulation running and sorting algorithm comparison. The bot [1] module contains classes for different bot strategies, the config [2] module handles loading configuration settings from a JSON file, the display [3] module manages user interface display, the game [4] module contains the core game logic, the leaderboard [5] module manages leaderboard records and rankings, the simulation [6] module runs simulations of bot gameplay and summarizes results, the sorting [7] module provides two different sorting algorithms for leaderboard management and the storage [8] module handles persistent storage of game history and log events.

from engine.bot import binaryBot, randomBot # [1]
from engine.config import loadConfig # [2]
from engine.display import createDisplay # [3]
from engine.game import Game # [4]
from engine.leaderboard import Leaderboard, makeRecord # [5]
from engine.simulation import runSimulation, summarizeResults, timeSort # [6]
from engine.sorting import getSorter # [7]
from engine.storage import Storage # [8]

# This section defines the global constants for the number of games to be played during the simulation and the random seed to ensure reproducibility of the simulation results. The simulationGames [1] constant is set to 1,000,000 to allow for performance testing and analysis of the bot gameplay. The simulationSeed [2] constant is set to 1 to start the random number generator with a fixed value ensuring that the same sequence of random numbers is generated each time the simulation is run. Change these constants as needed to adjust the number of games played during the simulation [1] and to change the random seed for different simulation results [2]. If this was to be a release version or for commercial use I would replace "simulationSeed = "number"  " with "simulationSeed = random.randint(1, 1000000)"" to generate a random seed for each simulation run. This will allow for different sequences of random numbers to be generated each time the simulation is run providing a more varied set of results for analysis.

simulationGames = 1000000 # [1]
simulationSeed = 1 # [2]

# This function generates a list of menu options based on the provided settings dictionary. It returns a list of strings representing the available options for the user to choose from. It checks the settings dictionary for the bot_mode and simulation_mode keys to determine which options to include in the menu [1]. If bot mode is enabled it adds the option to watch a bot game [2]. If simulation mode is enabled it adds the options to run a bot simulation and compare sorting algorithms [3]. If either mode is disabled it adds appropriate messages indicating that the mode is disabled and instructions to enable it in the config file. The function also includes default options for playing a game, viewing session and all-time leaderboards and exiting the program [4].

def menuOptions(settings):
    
    """This function generates a list of menu options based on the provided settings dictionary. It returns a list of strings representing the available options for the user to choose from."""
    
    # [1] Start with a list of default menu options for playing a game, viewing session and all-time leaderboards.
    
    options = ["Play a Game", "Session Leaderboard", "All-Time Leaderboard"]
    
    # [2] Check if bot mode is enabled in the settings dictionary and add the appropriate option to the menu else add a message indicating that bot mode is disabled and instructions to enable it in the config file.
    
    if settings["bot_mode"]:
        options.append("Watch a Bot Game")
    else:
        options.append("Bot mode is disabled in the config file. To enable it set 'bot_mode' to True in the config file.") 
    
    # [3] Check if simulation mode is enabled in the settings dictionary and add the appropriate options to the menu else add messages indicating that simulation mode is disabled and instructions to enable it in the config file.
    
    if settings["simulation_mode"]: 
        options.append("Run Bot Simulation") 
        options.append("Compare Sort Algorithms") 
    else: 
        options.append("Simulation mode is disabled in the config file.") 
        options.append("Compare Sort Algorithms is disabled. To enable both set 'simulation_mode' to True in the config file.") 
    
    # [4] Add the option to exit the program to the menu options list then return the complete list of menu options to be displayed to the user.
    
    options.append("Exit Program")
    return options

# This function prompts the user to enter their initials and validates the input [1]. It ensures that the initials are between 1 and 3 characters long consist of ASCII letters only and are not empty else if the input is valid it returns the initials in uppercase [2]. Finally if the user cancels the input it returns None [2].

def askValidInitials(screen):
    
    """This function prompts the user to enter their initials and validates the input. It ensures that the initials are between 1 and 3 characters long consist of ASCII letters only and are not empty. If the input is valid it returns the initials in uppercase. If the user cancels the input it returns None."""
    
    # [1] Start an infinite loop to continuously prompt the user for their initials until valid input is provided or the user cancels the input.
    
    while True:
        text = screen.getInitials()
        
        # [2] Check if the user canceled the input (text is None) and return None to indicate that no initials were provided then remove any leading or trailing whitespace from the input text to ensure accurate validation. Finally check if the length of the input text is between 1 and 3 characters and if it consists of ASCII letters only (no numbers or special characters). If the input is valid return the initials in uppercase to maintain consistency in the leaderboard records. If the input is invalid display an error message to the user indicating that the initials must be 1-3 letters and prompt them to retry.
        
        if text is None:
            return None
        
        text = text.strip()
        
        if 1 <= len(text) <= 3 and text.isascii() and text.isalpha():
            return text.upper()
        
        screen.showError("Initials must be 1-3 letters and no numbers or special characters. Please retry.")

# This function manages the gameplay for a human player. It creates a new game instance and then calls the playRound method of the currentGame [1] instance to start a round of the game and store the number of turns taken by the player in the turns variable. It then checks if player canceled the game [2]. Then it prompts the player for their initials and validates the input [3]. It then creates a record of the game played and updates the session and all-time leaderboards [4][5]. Finally it handles saving leaderboard data and logging events related to the game played [6].

def playHumanGame(screen, sessionBoard, allTimeBoard, settings, historyStorage, logStorage): 
    
    """This function manages the gameplay for a human player. It creates a new game instance, plays a round of the game, collects the player's initials, creates a record of the game played and updates the session and all-time leaderboards. It also handles saving leaderboard data and logging events related to the game played."""
    
    # [1] Create a new instance of the Game class with the attempt limit specified in the settings dictionary then call the playRound method of the currentGame instance to start a round of the game and store the number of turns taken by the player in the turns variable.
    
    currentGame = Game(attemptLimit = settings["attempt_limit"])
    turns = currentGame.playRound(screen)
    
    # [2] Check if the player canceled the game (turns is None) and return from the function if so.
    
    if turns is None:
        return
    
    # [3] Call the askValidInitials function to prompt the player for their initials and store the input in the initials variable. Check if the player canceled the input for initials (initials is None) and return from the function if so.
    
    initials = askValidInitials(screen)
    if initials is None:
        return
    
    # [4] Get the current date and time in ISO format with seconds precision and store it in the now variable. Call the makeRecord function to create a record of the game played with the player's initials, number of turns taken, current date and time and the player type ("human") and store it in the record variable.
    
    now = datetime.now().isoformat(timespec='seconds')
    record = makeRecord(initials, turns, now, "human")
    
    # [5] Call the addResult method of the sessionBoard instance to add the newly created record to the session leaderboard. Call the addResult method of the allTimeBoard instance to add the newly created record to the all-time leaderboard.
    
    sessionBoard.addResult(record)
    allTimeBoard.addResult(record) 
    
    # [6] Call the saveLeaderboardData method of the historyStorage instance to save the all-time leaderboard data and check if the operation was successful (returns False if it failed). If the save operation failed display an error message to the user indicating that the leaderboard data could not be saved and suggest checking the storage settings. Call the logEvent method of the logStorage instance to log an event indicating that a game was played by the player with their initials, number of turns taken, current date and time and that the record was added to the leaderboards.
    
    if not historyStorage.saveLeaderboardData(allTimeBoard.entries):
        screen.showError("Failed to save leaderboard data. Please check the storage settings.")
    
    logStorage.logEvent(f"Game played by {initials} in {turns} turns at {now}. Record added to leaderboards.")

# This function manages the gameplay for a bot player. It creates a new instance of the Game class [1] to allow the bot to play the game and displays the number of turns taken by the bot to guess the number [2]. If the bot is unable to guess the number within the allowed attempts it displays an appropriate message [2].

def playBotGame(screen):
    
    """This function manages the gameplay for a bot player. It creates a new instance of the Game class allows the bot to play the game and displays the number of turns taken by the bot to guess the number. If the bot is unable to guess the number within the allowed attempts it displays an appropriate message."""
    
    # [1] Call the play method of a new instance of the binaryBot class to allow the bot to play a new instance of the Game class.
    
    guesses = binaryBot().play(Game())
    
    # [2] Check if the bot was unable to guess the number within the allowed attempts (guesses is None) and display an appropriate message to the user. If the bot successfully guessed the number within the allowed attempts display a message indicating the number of turns taken by the bot to guess the number.
    
    if guesses is None:
        screen.showMessage("The bot was unable to guess the number within the allowed attempts.") 
    else:
        screen.showMessage(f"The bot guessed the number in {guesses} turns.")

# This function runs a simulation of the guessing game using different bot classes and summarizes the results of the simulation by calculating the fewest guesses, most guesses, total guesses and average guesses taken by each bot across all games played. It displays the summarized results for each bot class to the user [1].

def runSimulationOption(screen): 
    
    """This function runs a simulation of the guessing game using different bot classes and summarizes the results of the simulation by calculating the fewest guesses, most guesses, total guesses and average guesses taken by each bot across all games played. It displays the summarized results for each bot class to the user."""
    
    # [1] Loop through each bot class (binaryBot and randomBot) to run a simulation of the guessing game using that bot class and summarize the results of the simulation.
    
    for botClass in (binaryBot, randomBot):
        
        results = runSimulation(botClass, simulationGames, simulationSeed)
        fewest, most, average = summarizeResults(results)
        screen.showMessage(f"Simulation results for {botClass.__name__}:\nFewest guesses: {fewest}\nMost guesses: {most}\nAverage guesses: {average}")
    

# This function measures the time taken by different sorting algorithms to sort leaderboard data of varying sizes and displays the results to the user. It runs multiple rounds of sorting for each size and calculates the average time taken by each algorithm. The results are displayed in a formatted message to the user [1].

def runSortComparison(screen):
    
    """This function measures the time taken by different sorting algorithms to sort leaderboard data of varying sizes and displays the results to the user. It runs multiple rounds of sorting for each size and calculates the average time taken by each algorithm. The results are displayed in a formatted message to the user."""
    
    # [1] Loop through the results of the timeSort function which returns tuples containing the size of the leaderboard data, average time taken by insertion sort and average time taken by merge sort for that size. For each tuple unpack the values into size, insertionTime and mergeTime variables.
    
    for size, insertionTime, mergeTime in timeSort():
        screen.showMessage(f"{size:>6} records: Insertion Sort = {insertionTime:.5f} seconds, Merge Sort = {mergeTime:.5f} seconds")
    

# This function is the main starting point for the guessing engine application. It checks if the script is running in a frozen state (e.g. packaged as an executable using PyInstaller) to change the current working directory to the directory containing the exe for proper file access paths. If the script is not running in a frozen state (e.g. running as a regular Python script) it changes the current working directory to the directory containing the main.py file for proper file access [1]. It then loads configuration settings and problems from the config.json file [2]. Then it starts a loop to iterate through each problem in the problems list and the problems list from the history storage to log any issues or errors encountered during the loading of configuration settings and leaderboard data [3]. It creates a variable named running and sets it to True to control the main menu loop [4]. It starts the main menu loop which will continue until the running variable is set to False (when the user chooses to exit the program) [5]. Inside the loop it displays the main menu options to the user based on the settings dictionary, prompts the user for their menu choice and processes the input to determine which action to take based on the user's selection. It handles each menu option accordingly including playing a game, viewing leaderboards, running simulations, comparing sorting algorithms and exiting the program [6]. If the user provides an invalid menu choice it displays an error message and prompts them to retry. After the user chooses to exit the program it displays the session leaderboard one last time to show the final results of the session, logs an event indicating that the program has exited and displays a thank you message to the user [7].
def main(): # The main function that serves as the entry point for the guessing engine application
    
    """The main function serves as the entry point for the guessing engine application. It loads configuration settings, initializes display and storage objects, manages the main menu loop and handles user interactions for playing games, viewing leaderboards, running simulations and comparing sorting algorithms."""
    
    # [1] Check if the script is running in a frozen state (e.g. packaged as an executable using PyInstaller) to change the current working directory to the directory containing the exe for proper file access paths. If the script is not running in a frozen state (e.g. running as a regular Python script) change the current working directory to the directory containing the main.py file for proper file access.
    
    if getattr(sys, "frozen", False):
        os.chdir(Path(sys.executable).parent)
    else:
        os.chdir(Path(__file__).resolve().parent)
    
    # [2] Start by loading configuration settings and problems from the config.json file using the loadConfig [2.1] function and store them in the settings and problems variables respectively. Create a display object using the createDisplay function based on the use_rich setting in the settings dictionary [2.2]. Create storage objects for history and log data using the Storage class and the corresponding paths specified in the settings dictionary [2.3][2.4]. Load leaderboard data from the history storage into the history variable [2.5]. Get the appropriate sorting algorithm for the leaderboard based on the leaderboard_sort setting in the settings dictionary [2.6]. Create session and all-time leaderboard objects using the Leaderboard class and the selected sorting algorithm [2.7][2.8]. Load entries from the history variable into the all-time leaderboard [2.9].
    
    settings, problems = loadConfig("config.json") # [2.1]
    screen = createDisplay("rich" if settings["use_rich"] else "basic") # [2.2]
    historyStorage = Storage(settings["history_storage"])  # [2.3]
    logStorage = Storage(settings["log_storage"]) # [2.4]
    history = historyStorage.loadLeaderboardData() # [2.5]
    sorter = getSorter(settings["leaderboard_sort"]) # [2.6]
    sessionBoard = Leaderboard(sorter) # [2.7]
    allTimeBoard = Leaderboard(sorter) # [2.8]
    allTimeBoard.loadEntries(history) # [2.9]
    
    # [3] Start a loop to iterate through each problem in the problems list and the problems list from the history storage to log any issues or errors encountered during the loading of configuration settings and leaderboard data. For each problem encountered call the logEvent method of the logStorage object to log the problem for debugging and troubleshooting purposes.
    
    for problem in problems + historyStorage.problems:
        logStorage.logEvent(problem) 
    
    # [4] Create a variable named running and set it to True to control the main menu loop.
    
    running = True
    
    # [5] Start the main menu loop which will continue until the running variable is set to False (when the user chooses to exit the program). Inside the loop display the main menu options to the user based on the settings dictionary, prompt the user for their menu choice and process the input to determine which action to take based on the user's selection. Handle each menu option accordingly including playing a game, viewing leaderboards, running simulations, comparing sorting algorithms and exiting the program. If the user provides an invalid menu choice display an error message and prompt them to retry.
    
    while running:
        screen.showMenu(menuOptions(settings))
        choice = screen.getMenuChoice()
        
        if choice is not None:
            choice = choice.strip()
        
        # [6] While processing the user's menu choice check if the choice is None (user canceled input) and set running to False to exit the program [6.1]. If the choice is "1" call the playHumanGame function to allow the user to play a game [6.2]. If the choice is "2" call the showLeaderboard method of the screen object to display the session leaderboard [6.3]. If the choice is "3" call the showLeaderboard method of the screen object to display the all-time leaderboard [6.4]. If the choice is "4" and bot mode is enabled in settings call the playBotGame function to allow a bot to play a game [6.5]. If the choice is "5" and simulation mode is enabled in settings call the runSimulationOption function to run a bot simulation [6.6]. If the choice is "6" and simulation mode is enabled in settings call the runSortComparison function to compare sorting algorithms [6.7]. If the choice is "7" display an error message indicating that an option must be selected from the menu and set running to False to exit the program [6.8].
        
        if choice is None: # [6.1]
            running = False
        elif choice == "1": # [6.2]
            playHumanGame(screen, sessionBoard, allTimeBoard, settings, historyStorage, logStorage)
        elif choice == "2": # [6.3]
            screen.showLeaderboard(sessionBoard.getRanked(), "Session Leaderboard")
        elif choice == "3": # [6.4]
            screen.showLeaderboard(allTimeBoard.getRanked(), "All-Time Leaderboard")
        elif choice == "4" and settings["bot_mode"]: # [6.5]
            playBotGame(screen)
        elif choice == "5" and settings["simulation_mode"]: # [6.6]
            runSimulationOption(screen)
        elif choice == "6" and settings["simulation_mode"]: # [6.7]
            runSortComparison(screen) 
        elif choice == "7": # [6.8]
            running = False
            screen.showError("Please pick an option from the menu.")
        
    # [7] After the user chooses to exit the program display the session leaderboard one last time to show the final results of the session. The getRanked method of the sessionBoard instance is called to retrieve the ranked entries for the session leaderboard. Log an event indicating that the program has exited and the session leaderboard has been displayed for record-keeping and debugging purposes. Finally display a thank you message to the user to express appreciation for using the guessing engine application and provide a positive user experience.
    
    screen.showLeaderboard(sessionBoard.getRanked(), "Session Leaderboard")
    logStorage.logEvent("Program exited. Session leaderboard displayed.")
    screen.showThankYou()
    

# This block checks if the script is being run as the main program (not imported as a module) to execute the main function and start the guessing engine application. It ensures that the main function is only called when the script is executed directly.

if __name__ == "__main__":
    
    """This block checks if the script is being run as the main program (not imported as a module) to execute the main function and start the guessing engine application. It ensures that the main function is only called when the script is executed directly."""
    
    main()
