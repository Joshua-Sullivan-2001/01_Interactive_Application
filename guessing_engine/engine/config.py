# config.py: stores configuration values for the game

# This module script defines the default configuration settings for the game and provides functions to load and validate these settings from a JSON configuration file. The defaults dictionary contains key-value pairs representing various configuration options such as whether to use the rich library for enhanced console output, whether the game is in bot mode or simulation mode, the sorting algorithm for the leaderboard, file paths for storing game history and logs and the maximum number of attempts allowed for a player. The hasRightType function checks if a given value is of the correct type for a specific setting, while the loadConfig function reads the configuration from a specified JSON file, validates the settings and returns the final configuration along with any problems encountered during loading.

# TODO: add Doxygen-style comments to this module "config.py".
# TODO: add more configuration options such as min_value, max_value, simulation_games, simulation_seed, bot_strategy and difficulty. Update the defaults dictionary and hasRightType to match.
# TODO: replace the hard-coded name tuples in hasRightType with one schema dictionary that maps each setting to its type and allowed values so a new setting only needs adding in one place.
# TODO: check leaderboard_sort against the allowed values ("insertion" and "merge") and report a problem for unknown values. getSorter currently falls back to insertion sort without telling anyone.
# TODO: report unknown settings in config.json as a warning so typos such as "use_rcih" are noticed instead of being silently ignored.
# TODO: store the settings in a dataclass instead of a plain dictionary so a mistyped setting name is caught straight away instead of raising a KeyError later.
# TODO: add a saveConfig function that writes the current settings back to config.json if they are changed while the game is running.
# TODO: give the user the ability to reset the configuration to the default values by overwriting config.json with the defaults dictionary.
# TODO: add a config_version setting and migration functions so config files from older versions of the game still load correctly after the structure changes.
# TODO: let terminal users override settings with command-line arguments (for example --rich, --attempt-limit 10) using argparse, checking each overridden value with hasRightType.
# TODO: let environment variables override settings (for example GUESSING_ENGINE_USE_RICH=true) for packaged or automated runs.
# TODO: resolve the history_storage and log_storage paths relative to the folder holding config.json instead of the current working directory.
# TODO: document every option in the README with its purpose, type, default value and allowed values.
# TODO: keep any sensitive values added in the future (such as an API key for an online leaderboard) out of config.json and load them from environment variables or a file listed in .gitignore.
# TODO: add a settings screen in the menu (and later a GUI) for viewing and changing configuration options without editing the JSON file by hand.

# Import the inbuilt json module to read and write JSON files and the Path class from the pathlib module to handle file paths.

import json
from pathlib import Path

# Define the default configuration settings for the game in a dictionary called defaults. Each key represents a specific setting and its corresponding value represents the default value for that setting. Use_rich: A boolean indicating whether to use the rich library for enhanced console output (default is False)[1]. Bot_mode: A boolean indicating whether the game is in bot mode (True) or human mode (False) (default is False)[2]. Simulation_mode: A boolean indicating whether the game is running in simulation mode (True) or normal mode (False) (default is False)[3]. 
# Leaderboard_sort: A string indicating the sorting algorithm to use for the leaderboard (default is "insertion")[4]. History_storage: A string indicating the file path for storing the game history in JSON format (default is "data/history.json")[5]. Log_storage: A string indicating the file path for storing the game log in text format (default is "data/game.log")[6]. Attempt_limit: An integer indicating the maximum number of attempts allowed for a player (None means unlimited attempts) (default is None)[7].

defaults = {
    "use_rich": False, # [1]
    "bot_mode": False, # [2]
    "simulation_mode": False, # [3]
    "leaderboard_sort": "insertion", # [4]
    "history_storage": "data/history.json", # [5]
    "log_storage": "data/game.log", # [6]
    "attempt_limit": None, # [7]
}

# This function checks if the value is of the right type for the given setting name. Boolean settings [1] should have boolean values, string settings [2] should have string values and the "attempt_limit" setting [3] should have either None or an integer greater than or equal to 1 then return True otherwise return False.

def hasRightType(name, value):
    
    """Check if the value is of the right type for the given setting name"""
    
    # [1] Check if the setting name is one of the boolean settings and return True if the value is a boolean otherwise return False
    
    if name in ("use_rich", "bot_mode", "simulation_mode"):
        return isinstance(value, bool)
    
    # [2] Check if the setting name is one of the string settings and return True if the value is a string otherwise return False
    
    if name in ("leaderboard_sort", "history_storage", "log_storage"): 
        return isinstance(value, str) 
    
    # [3] Check if the setting name is "attempt_limit" and return True if the value is None (indicating unlimited attempts) or an integer greater than or equal to 1 otherwise return False
    
    if name == "attempt_limit":
        if value is None:
            return True 
        return isinstance(value, int) and not isinstance(value, bool) and value >= 1
    
    return False

# This function starts by creating a copy of the default settings and initializing an empty list to hold any problems encountered while loading the configuration [1]. It then checks if the specified config file exists at the given path. If it does not exist it appends a message to the problems list indicating that the config file is missing and defaults will be used before returning the default settings and the problems list [2]. If the config file exists it attempts to open and read its contents as JSON data. If an error occurs while trying to open or read the config file (e.g. file access issues or invalid JSON) it appends a message to the problems list indicating that the config file is broken and defaults will be used. 
# It then returns the default settings and the problems list [3]. If the loaded data is not a dictionary (i.e. the config file is not in the expected format) it appends a message to the problems list indicating that the config file is broken and defaults will be used and returns the default settings and the problems list [4]. Finally it iterates through each setting name in the defaults dictionary and checks if it is present in the loaded data from the config file. If it is present it checks if the value for that setting name in the loaded data is of the right type using the hasRightType function. If it is of the right type it updates the settings dictionary with that value. Otherwise it appends a message to the problems list indicating that the value is of the wrong type for that setting name [5]. The function then returns the final settings dictionary and any problems encountered while loading the configuration [6].

def loadConfig(path):
    
    """Load the configuration from a JSON file returning the settings and any problems"""
    
    # [1] Initialize the settings dictionary with the default values and an empty list to hold any problems encountered while loading the configuration.
    
    settings = dict(defaults)
    problems = []

    # [2] Check if the config file exists at the specified path. If it does not exist append a message to the problems list indicating that the config file is missing and defaults will be used and return the default settings and the problems list.
    
    if not Path(path).is_file():
        problems.append("config file missing so defaults used") 
        return settings, problems

    # [3] Try to open the specified config file and load its contents as JSON data excepting any OSError (file access issues) or ValueError (invalid JSON) that occurs while trying to open or read the config file. If an error occurs append a message to the problems list indicating that the config file is broken and defaults will be used and return the default settings and the problems list.
    
    try:
        with open(path, "r", encoding = "utf-8") as file:
            data = json.load(file) 
    except (OSError, ValueError): 
        problems.append("config file broken so defaults used") 
        return settings, problems

    # [4] Check if the loaded data is not a dictionary (i.e. the config file is not in the expected format). If it is not a dictionary append a message to the problems list indicating that the config file is broken and defaults will be used and return the default settings and the problems list.

    if not isinstance(data, dict):
        problems.append("config file broken so defaults used") 
        return settings, problems 

    # [5] Iterate through each setting name in the defaults dictionary and check if the setting name is present in the loaded data from the config file. If it is present check if the value for the setting name in the loaded data is of the right type using the hasRightType function. If it is of the right type update the settings dictionary with the value from the loaded data. If it is not of the right type append a message to the problems list indicating that the value is of the wrong type for the setting name.

    for name in defaults:
        if name in data: 
            if hasRightType(name, data[name]): 
                settings[name] = data[name] 
            else: 
                problems.append("wrong type for " + name) 

    # [6] Return the final settings dictionary and the problems list indicating any issues encountered while loading the configuration.
    
    return settings, problems
