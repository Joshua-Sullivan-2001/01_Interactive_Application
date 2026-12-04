# simulation.py: runs multiple rounds of the game and manages the overall flow

# This module script is responsible for running multiple rounds of the guessing game simulation, managing the overall flow of the simulation and measuring the performance of different sorting algorithms on leaderboard data.

# TODO: add Doxygen-style comments to this module "simulation.py".
# TODO: use a random.Random(seed) instance passed to the Game and the bot instead of calling random.seed, which changes the global random state for the whole program.
# TODO: count the games the bot failed to finish instead of silently dropping them, and show a success rate alongside the summary.
# TODO: add the median, standard deviation and the full spread of guess counts to summarizeResults.
# TODO: show a progress bar while the simulation runs (for example with rich.progress) and let the user cancel with Ctrl+C, because 1,000,000 games take a while.
# TODO: speed up large simulations by spreading the games across CPU cores with multiprocessing.
# TODO: compare every bot class automatically, including any new bots added to bot.py, and show the results side by side.
# TODO: add a function to draw charts of the simulation and sorting results, for example a histogram of guesses for each bot and a line graph of sort time against size.
# TODO: add functions to save the simulation and sorting results to a CSV or JSON file and load them again for later analysis.
# TODO: make timeSort include every sorter from the sorting module automatically and time best case and worst case data (already sorted and reversed lists) as well as random data.
# TODO: report the fastest run as well as the average in timeSort and do a warm-up run first, or use the timeit module, to reduce noise in the timings.
# TODO: read sortSizes and repeats from config.json instead of hard-coding them.
# TODO: add command-line arguments for the simulation settings, such as the number of games, the seed and which sorting algorithms to time.
# TODO: add a GUI for setting the simulation parameters and viewing the results.

# Import the random [1] and time [2] modules to assist with generating random numbers for the simulation and measuring how long the sorting algorithms take. The random module is used to generate random numbers for the guessing game while the time module is used to measure the time taken by different sorting algorithms to sort leaderboard data.

import random # [1]
import time # [2]

# Import self-defined modules for the simulation. It imports the Game [1] class, the getTurns [2] function and the insertionSorter and mergeSorter [3] classes from the engine folder to create and manage game instances, get the number of turns from each record and sort the leaderboard data.

from engine.game import Game # [1]
from engine.leaderboard import getTurns # [2]
from engine.sorting import insertionSorter, mergeSorter # [3]

# Global variables for the simulation. These variables define the sizes of the leaderboard data to be sorted and the number of times each sorting algorithm will be run for each size to get an average performance measurement.

sortSizes = [10, 100, 500, 1000, 2000, 4000, 6000, 8000, 10000] # [1]
repeats = 5 # [2]

# This function sets the random seed for the simulation, creates an empty list to store the results of each game [1], loops through the specified number of games to be played in the simulation [2], creates a new instance of the Game class and the specified bot class for each game [3], appends the number of guesses taken by the bot to the results list if the bot successfully guessed the number [4] and finally returns the list of results containing the number of guesses taken by the bot for each game played in the simulation [5].

def runSimulation(botClass, games, seed):
    
    """Runs a simulation of the guessing game using the specified bot class for a given number of games and a random seed."""
    
    # [1] Set the random seed to ensure reproducibility of the simulation results. Then initialize an empty list to store the results of each game played by the bot. Each entry in this list will represent the number of guesses taken by the bot to correctly guess the number in a single game.
    
    random.seed(seed)
    results = []
    
    # [2] Loop through the specified number of games to be played in the simulation. For each iteration a new game instance will be created and the bot will attempt to guess the number.
    
    for _ in range(games):
        
        # [3] Create a new instance of the Game class for the current game and an instance of the specified bot class that will be used to play the current game. The bot will then attempt to guess the number and the number of guesses taken will be returned and stored in the variable guesses.
        
        currentGame = Game()
        bot = botClass()
        guesses = bot.play(currentGame)
        
        # [4] If the bot successfully guessed the number (i.e. guesses is not None) append the number of guesses taken by the bot to the results list. If the bot failed to guess the number it will return None and it will not record that game in the results.
        
        if guesses is not None:
            results.append(guesses)
    
    # [5] Then return the list of results containing the number of guesses taken by the bot for each game played in the simulation. This list will be used later to summarize the performance of the bot across all games played.
    
    return results

# This function checks if the results list is empty indicating that no games were played or the bot failed to guess the number in all games [1], initializes the fewestGuesses, mostGuesses and totalGuesses variables to track the minimum, maximum and total number of guesses taken by the bot across all games played [2], loops through the results list to update the fewestGuesses, mostGuesses and totalGuesses variables based on the number of guesses taken by the bot in each game [3] and finally returns a tuple containing the fewest guesses, most guesses and average guesses taken by the bot across all games played [4].

def summarizeResults(results):
    
    """Summarizes the results of the simulation by calculating the fewest guesses, most guesses, total guesses and average guesses taken by the bot across all games played."""
    
    # [1] Check if the results list is empty indicating that no games were played or the bot failed to guess the number in all games. If the results list is empty return a tuple of zeros to indicate that there were no valid results to summarize.
    
    if len(results) == 0:
        return 0, 0, 0
    
    # [2] Initialize the fewestGuesses, mostGuesses and totalGuesses variables to track the minimum, maximum and total number of guesses taken by the bot across all games played. The fewestGuesses and mostGuesses variables are initialized to the first result in the results list while the totalGuesses variable is initialized to zero.
    
    fewestGuesses = results[0]
    mostGuesses = results[0]
    totalGuesses = 0 
    
    # [3] Loop through the results list to update the fewestGuesses, mostGuesses and totalGuesses variables based on the number of guesses taken by the bot in each game.
    
    for result in results:
        if result < fewestGuesses:
            fewestGuesses = result
        if result > mostGuesses:
            mostGuesses = result
        totalGuesses += result
    
    # [4] Finally return a tuple containing the fewest guesses, most guesses and average guesses taken by the bot across all games played. The average is calculated by dividing the totalGuesses by the number of valid results in the results list.
    
    return fewestGuesses, mostGuesses, totalGuesses / len(results)

# This function measures the time taken by different sorting algorithms to sort leaderboard data of varying sizes. It runs multiple rounds of sorting for each size and calculates the average time taken by each algorithm. It first creates a new instance of the random.Random class with a fixed seed [1]. Then it loops through each size in the sortSizes list to generate random leaderboard data entries for that size [2]. Then it creates a new list called data to store the leaderboard data for the current size [3]. It then loops through the range of the current size to generate random leaderboard data entries for that size [4]. 
# 
# For each size it creates a new list called row to store the results for that size [5]. It then loops through each sorting algorithm (insertionSorter and mergeSorter) to measure the time taken by each algorithm to sort the leaderboard data for that size [6]. For each sorting algorithm it runs multiple rounds of sorting and calculates the average time taken [7-10]. Finally it appends the row list as a tuple to the rows list to store the results for that size [11] and returns the list of rows containing the results of the sorting time measurements for each size in sortSizes [12].

def timeSort():
    
    """Measures the time taken by different sorting algorithms to sort leaderboard data of varying sizes. It runs multiple rounds of sorting for each size and calculates the average time taken by each algorithm."""
    
    # [1] Create a new instance of the random.Random class with a fixed seed value of 1. This ensures that the random numbers generated for the simulation are consistent across different runs allowing for reproducibility of the results. Then create an empty list to store the results of the sorting time measurements for each size in sortSizes.
    
    seedGenerator = random.Random(1)
    rows = []
    
    # [2] Loop through each size in the sortSizes list to measure the time taken by different sorting algorithms for that specific size of leaderboard data. For each size it will generate random leaderboard data entries, run multiple rounds of sorting using different algorithms and calculate the average time taken by each algorithm for that size.
    
    for size in sortSizes:
        
        # [3] Create a new list called data to store the leaderboard data for the current size. This list will be populated with random entries representing the number of turns taken by players in the game. Each entry is a dictionary containing a random number of turns (between 1 and 50) taken by players in the game.
        
        data = []
    
        # [4] Loop through the range of the current size to generate random leaderboard data entries for the current size. Each entry is a dictionary containing a random number of turns (between 1 and 50) taken by players in the game. This simulates the leaderboard data that will be sorted by different algorithms.
    
        for _ in range(size):
            data.append({"turns": seedGenerator.randint(1, 50)})
        
        # [5] Create a new list called row to store the results for the current size of leaderboard data. The first element of the row list is the current size, followed by the average time taken by each sorting algorithm for that size.
        
        row: list[float] = [size]
        
        # [6] Loop through each sorting algorithm (insertionSorter and mergeSorter) to measure the time taken by each algorithm to sort the leaderboard data for the current size. For each sorting algorithm it will run multiple rounds of sorting and calculate the average time taken.
        
        for sorter in (insertionSorter(), mergeSorter()):
            
            # [7] Create a variable to accumulate the total time taken by the current sorting algorithm across multiple rounds of sorting for the current size. This will be used to calculate the average time taken by the algorithm after running it multiple times.
            
            total = 0.0
            
            # [8] loop through the specified number of repeats to run the sorting algorithm multiple times for the current size and calculate the average time taken
            
            for _ in range(repeats):
                
                # [9] Record the start time before running the sorting algorithm to measure the time taken for sorting then call the orderItems method of the current sorting algorithm passing in the leaderboard data and the getTurns function to sort the data based on the number of turns taken by players. After sorting calculate the time taken for sorting by subtracting the start time from the current time after sorting and accumulate it in the total variable.
                
                start = time.perf_counter()
                sorter.orderItems(data, getTurns) 
                total += time.perf_counter() - start
                
            # [10] Append the average time taken by the current sorting algorithm for the current size to the row list. The average is calculated by dividing the total time taken by the number of repeats.
            
            row.append(total / repeats)
        
        # [11] Append the row list as a tuple to the rows list to store the results for the current size of leaderboard data. Each row will contain the size and the average time taken by each sorting algorithm for that size.
        
        rows.append(tuple(row)) 
    
    # [12] Return the list of rows containing the results of the sorting time measurements for each size in sortSizes. Each row will contain the size and the average time taken by each sorting algorithm for that size.
    
    return rows
