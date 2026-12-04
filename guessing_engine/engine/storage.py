# storage.py: manages the storage of player turns taken and the leaderboard

# This module script provides a Storage class that handles reading from and writing to a JSON file for storing player data and leaderboard information. It includes methods for loading turns taken, saving turns taken and managing the leaderboard. The class also includes utility methods for clearing the leaderboard data, converting the leaderboard data to a raw text format and logging events with timestamps.

# TODO: add Doxygen-style comments to this module "storage.py".
# TODO: keep a backup of a broken history.json (for example rename it to history.json.broken) before the next save. At the moment a broken file loads as an empty list and the next save overwrites it so all old scores are lost.
# TODO: report broken JSON with its own problem message. A JSON error currently ends up reported as "Data is not a list."
# TODO: change the "History file not found" message in loadLeaderboardData, which is shown when the file exists but cannot be read, to something accurate such as "History file could not be read".
# TODO: use OSError instead of os.error, which is an old alias for the same thing.
# TODO: make isGoodEntry also check the source key and refuse booleans as turns, since Python treats True as the number 1.
# TODO: move logging out of the Storage class into its own Logger class or use Python's logging module, because the same class currently handles both history and log files.
# TODO: add log levels (INFO, WARNING, ERROR) and log rotation so game.log does not grow forever.
# TODO: lock the history file while saving so two copies of the game running at once cannot overwrite each other's scores.
# TODO: add a menu option that uses convertToRawText to export the leaderboard to a text or CSV file. The function exists but is not used yet.
# TODO: use a more robust storage solution such as SQLite or cloud storage, with backups and recovery to prevent data loss.
# TODO: let different storage backends (JSON, SQLite, cloud) be used interchangeably by creating an abstract base class with one subclass for each storage type.
# TODO: store a version number with the saved data and add migration functions that convert old data formats to the new one when loading.
# TODO: add a checksum or signature to history.json to detect hand-edited scores if the leaderboard is ever shared online.

# Import modules for handling JSON data, interacting with the operating system and managing timestamps

import json
import os
from datetime import datetime

# The Storage class holds the methods for managing player data and leaderboard data. It provides functionality to load and save player turns taken, manage the leaderboard, clear leaderboard data, convert leaderboard data to a raw text format and log events with timestamps.

class Storage:

    """The base Storage class provides methods to manage the storage of player turns taken and leaderboard data. It handles reading from and writing to a JSON file ensuring that the data is persisted across game sessions. The class includes methods for loading turns taken, saving turns taken and managing the leaderboard."""

    # This function initializes the Storage class with a filename for the leaderboard JSON file. If no filename is provided it defaults to 'leaderboard.json'. It also initializes an empty list to hold any problems encountered during storage operations [1].

    def __init__(self, filename = "leaderboard.json"):
        
        """Start the Storage class with a filename for the leaderboard JSON file. If no filename is provided it defaults to 'leaderboard.json'."""
        
        # [1] Store the provided filename as an instance variable for later use in reading and writing data and initialize an empty list to hold any problems encountered during storage operations.
        
        self.filename = filename
        self.problems = []

    # This function loads the player turns taken from the JSON file. It starts by resetting the problems list to ensure it only contains issues from the current load operation [1]. It checks if the leaderboard JSON file exists and returns an empty list if it does not [2]. It attempts to open and read the file, catching any OS-related errors and logging them in the problems list [3][4]. If the file is empty or contains only whitespace it returns an empty list [5]. It tries to parse the JSON data and checks if it is a list, logging any errors in the problems list [6][7]. It then iterates through each entry in the parsed data, checking if it is a valid player data entry using the isGoodEntry method, appending valid entries to a good list and logging invalid entries in the problems list [8][9][10][11]. Finally it returns the list of valid player data entries that were successfully loaded from the JSON [12].

    def loadLeaderboardData(self):
        
        """Loads the player turns taken from the JSON file. If the file does not exist it returns an empty list."""
        
        # [1] Reset the problems list to ensure it only contains issues from the current load operation. This is important to avoid carrying over problems from previous load operations which may not be relevant to the current operation.
        
        self.problems = []
        
        # [2] Check if the leaderboard JSON file exists. If it does not exist return an empty list indicating that no turns taken are available. This is important for first-time users or when the leaderboard has not been created yet.
        
        if not os.path.exists(self.filename):
            return []
        
        # [3] Try to open the leaderboard JSON file and read its contents. If there is an error while opening or reading the file it is caught and logged in the problems list.
        
        try:
            with open(self.filename, "r", encoding = "utf-8") as file:
                text = file.read()
        
        # [4] Catch any OS-related errors that occur while trying to open or read the file. If an error occurs log it in the problems list and return an empty list indicating that no valid turns taken data could be loaded from the file.
        
        except os.error:
                self.problems.append("History file not found")
                return []
        
        # [5] Check if the file is empty or contains only whitespace. If it is return an empty list indicating no turns taken are available.
        
        if text.strip() == "":
            return []
        
        # [6] Try to parse the JSON data from the file contents. If the parsing fails due to invalid JSON format log the error in the problems list and return an empty list indicating that no valid turns taken data could be loaded from the file.
        
        try:
            data = json.loads(text)
        except ValueError:
            data = None
        
        # [7] Check if the parsed data is not a list which is the expected format for player turns taken. If it is not a list log the error in the problems list and return an empty list indicating that no valid turns taken data could be loaded from the file.
        
        if not isinstance(data, list):
            self.problems.append("Data is not a list.") 
            return [] 
        
        # [8] Create an empty list to hold valid player data entries.
        
        good = []
        
        # [9] Loop through each entry in the parsed data list and check if it is a valid player data entry using the isGoodEntry method. If it is valid append it to the good list otherwise log an error message in the problems list indicating that the entry is invalid.
        
        for entry in data: 
            
            # [10] Check if the current entry is a valid player data entry using the isGoodEntry method. If it is valid append it to the good list otherwise log an error message in the problems list indicating that the entry is invalid.
            
            if self.isGoodEntry(entry):
                good.append(entry)
            
            # [11] Log an error message in the problems list indicating that the entry is invalid.
            
            else: 
                self.problems.append(f"Invalid entry: {entry}") 
        
        # [12] Return the list of valid player data entries that were successfully loaded from the JSON.
        
        return good 
    
    # This function checks if a given entry is a valid player data entry. A valid entry is a dictionary that contains the keys 'initials', 'turns' and 'timestamp' with appropriate data types. The 'initials' key should be a string, 'turns' should be an integer and 'timestamp' should be a string. If all conditions are met it returns True otherwise it returns False [1].
    
    def isGoodEntry(self, entry):
        
        """Checks if the given entry is a valid player data entry. A valid entry is a dictionary that contains the keys 'initials', 'turns' and 'timestamp' with appropriate data types"""
        
        # [1] Check if the entry is a dictionary and contains the required keys with the correct data types. The 'initials' key should be a string, 'turns' should be an integer and 'timestamp' should be a string. Return True if all conditions are met otherwise return False.
        
        return isinstance(entry, dict) and isinstance(entry.get("initials"), str) and isinstance(entry.get("turns"), int) and isinstance(entry.get("timestamp"), str)

    # This function saves the player turns taken to the JSON file. It first checks if the provided data is a list which is the expected format for player turns taken. If it is not a list it returns False indicating that the save operation failed due to incorrect data format [1]. It creates a temporary filename by appending ".tmp" to the original filename. This is used to write the data to a temporary file before replacing the original file to ensure data integrity [2]. Then it attempts to write the data to the temporary file and then replace the original file with the temporary file. This is done to ensure that the data is saved atomically and to prevent data corruption in case of a failure during the write operation [3].
    # It ensures that the directory for the temporary file exists and then opens the temporary file in write mode with UTF-8 encoding. It writes the provided data to the temporary file in JSON format with an indentation of 4 spaces for readability. It then replaces the original leaderboard JSON file with the temporary file to ensure that the data is saved atomically [4][5]. If the save operation is successful it returns True [6]. If any OS-related errors, TypeErrors or ValueErrors occur during the file write operation or JSON creation it logs the error in the problems list and returns False indicating that the save operation failed due to an error during file write or JSON creation [7][8].

    def saveLeaderboardData(self, data):
        
        """Saves the leaderboard data to a JSON file."""
        
        # [1] Check if the provided data is a list which is the expected format for player turns taken. If it is not a list return False indicating that the save operation failed due to incorrect data format.
        
        if not isinstance(data,list):
            return False
        
        # [2] Create a temporary filename by appending ".tmp" to the original filename. This is used to write the data to a temporary file before replacing the original file to ensure data integrity.
        
        temp_filename = self.filename + ".tmp"
        
        # [3] Try to write the data to the temporary file and then replace the original file with the temporary file. This is done to ensure that the data is saved atomically and to prevent data corruption in case of a failure during the write operation.
        
        try:
            
            # [4] Ensure the directory for the temporary file exists. Then open the temporary file in write mode with UTF-8 encoding and write the provided data to it in JSON format with an indentation of 4 spaces for readability. Finally replace the original leaderboard JSON file with the temporary file to ensure that the data is saved atomically.
            
            folder = os.path.dirname(self.filename)
            if folder != "":
                os.makedirs(folder, exist_ok = True) 
            
        # [5] Write the provided data to the temporary file in JSON format with an indentation of 4 spaces for readability. Then replace the original leaderboard JSON file with the temporary file to ensure that the data is saved atomically. This helps prevent data corruption in case of a failure during the write operation.
            
            with open(temp_filename, "w", encoding = "utf-8") as file:
                json.dump(data, file, indent = 4) 
            os.replace(temp_filename, self.filename)
            
            # [6] If the save operation is successful return True.
            
            return True
        
        # [7] Catch any OS-related errors, TypeErrors or ValueErrors that occur during the file write operation or JSON creation. If an error occurs log it in the problems list and return False indicating that the save operation failed due to an error during file write or JSON creation.
        
        except (os.error, TypeError, ValueError):
            self.problems.append("Failed to save leaderboard data.")
            
            # [8] Return False indicating that the save operation failed due to an error during file write or JSON creation.
            
            return False
    
    # Utility methods for managing the leaderboard data
    
    # This function clears the leaderboard data by saving an empty list to the JSON file [1]. This effectively resets the leaderboard by removing all existing entries. It calls the saveLeaderboardData method with an empty list as the argument to perform the clearing operation.
    
    def clearLeaderboardData(self):
        
        """Clears the leaderboard data by saving an empty list to the JSON file."""
        
        # [1] Save an empty list to the JSON file to clear the leaderboard data. This effectively resets the leaderboard by removing all existing entries.
        
        self.saveLeaderboardData([]) 

    # This function converts the leaderboard data to a raw text format for displaying the leaderboard [1]. It takes the leaderboard data as input and returns a string with each entry's initials, turns and timestamp joined with a newline character.
    
    def convertToRawText(self, data):
        
        """Converts the leaderboard data to a raw text format. Each entry's initials, turns and timestamp are joined with a newline character to create a human-readable format for displaying the leaderboard."""
        
        # [1] Convert the leaderboard data to a raw text format by joining each entry's initials, turns and timestamp with a newline character. This can be used for displaying the leaderboard in a human-readable format.
        
        return "\n".join([f"{entry['initials']} - {entry['turns']} turns - {entry['timestamp']}" for entry in data])
    
    # This function logs an event to a log file with a timestamp. It takes a string as input and appends it to the log file with the current timestamp prepended. If the log file does not exist it is created. If there is an error while logging the event it is recorded in the problems list [1][2][3][4][5].
    
    def logEvent(self, text):
        
        """Logs an event to a log file with a timestamp. The log file is created if it does not exist and the event is appended to the file. If there is an error while logging the event it is recorded in the problems list."""
        
        # [1] Try to log the event to the log file with a timestamp. If there is an error while logging the event it is recorded in the problems list.
        
        try:
            
            # [2] Get the directory path of the log file to ensure that the directory exists before writing the log entry. If the folder path is not empty which indicates that the log file is not in the current working directory create the directory path if it does not exist. The exist_ok parameter is set to True to avoid raising an error if the directory already exists.
            
            folder = os.path.dirname(self.filename)
            if folder != "": 
                os.makedirs(folder, exist_ok = True)
            
            # [3] Get the current timestamp in the format "YYYY-MM-DD HH:MM:SS" to prepend to the log entry for tracking when the event occurred. This timestamp will be included in the log entry to provide context for when the event was logged.
            
            stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 
            
            #[4] Open the log file in append mode with UTF-8 encoding to add the new log entry without overwriting existing entries. Write the log entry to the log file with the timestamp prepended. Each log entry is written on a new line for readability.
            
            with open(self.filename, "a", encoding = "utf-8") as file: 
                file.write(f"[{stamp}] {text}\n")
        
        # [5] Catch any OS-related errors that occur while trying to open or write to the log file. If an error occurs log it in the problems list and continue execution without raising an exception allowing the program to continue running even if logging fails.
        
        except os.error: 
            self.problems.append("Failed to log event.") 
            pass
