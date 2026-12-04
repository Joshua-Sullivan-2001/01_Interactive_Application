# leaderboard.py: manages the list of players and their turns taken, providing methods to add new records, retrieve ranked records and load saved entries.

# This module script is responsible for managing the leaderboard of the number guessing game. It defines functions to create records and retrieve the number of turns taken by a player as well as a Leaderboard class that manages the list of players and their turns taken. The Leaderboard class provides methods to add new records, retrieve ranked records and load saved entries.

# TODO: add Doxygen-style comments to this module "leaderboard.py".
# TODO: rename the Leaderboard methods and functions consistently and turn makeRecord into a dataclass so records have fixed fields instead of loose dictionary keys.
# TODO: check that turns is a whole number in addResult before comparing it. A record holding turns as text such as "5" currently raises a TypeError instead of being refused.
# TODO: check saved records more strictly when they are loaded (initials of 1 to 3 letters, turns in a sensible range and a valid ISO timestamp) so a hand-edited history.json cannot add bad data.
# TODO: make the tie-break rule explicit by sorting on turns then timestamp instead of relying on the order the records were added.
# TODO: handle getTop being given 0 or a negative number.
# TODO: use a more efficient data structure for storing records, such as keeping the list sorted on insert with bisect or using a heap, to speed up adding and ranking records.
# TODO: keep separate leaderboards for each difficulty level or attempt limit so scores from easier games are not ranked against harder ones.
# TODO: cap the size of the all-time leaderboard or archive old records so the history file does not grow forever.
# TODO: use a database or cloud storage for the leaderboard records so they can be accessed across multiple devices.
# TODO: let players view their own records and statistics, such as their average turns, best score and history over time.
# TODO: let players compare their records and statistics with other players.
# TODO: let players challenge their friends to beat their best score.
# TODO: let players filter the leaderboard by date range or difficulty level.
# TODO: let players customize their initials and add an avatar for the leaderboard.
# TODO: add a filter for offensive initials and a way to report inappropriate entries once leaderboards are shared online.
# TODO: let players set goals and track their progress towards them.
# TODO: add rewards and achievements for reaching milestones on the leaderboard.
# TODO: review the security of the leaderboard again if it is moved online, covering input validation, injection and tampering with scores.

# This function returns the number of turns taken by a player from a record dictionary [1]. It is used as a key for sorting records in the leaderboard.

def getTurns(record):
    
    """The key the sorters will use. The fewer turns the better the score"""
    
    # [1] Return the number of turns taken by a player from a record dictionary.
    
    return record["turns"]

# This function creates a new record for the leaderboard with player initials, turns taken, timestamp and source. It returns the new record as a dictionary [1] to ease saving as a JSON file.

def makeRecord(initials, turns, timestamp, source):
    
    """Builds initial base record for leaderboard to use as a dictionary to ease saving as JSON file"""
    
    # [1] Return a new record for the leaderboard as a dictionary with player initials, turns taken, timestamp and source.
    
    return {"initials": initials, "turns": turns, "timestamp": timestamp, "source": source}

# The Leaderboard class that manages the list of players and their turns taken, providing methods to add new records, retrieve ranked records and load saved entries.

class Leaderboard:
    
    """Leaderboard class to manage the list of players and their turns taken"""

    # This function initializes the Leaderboard class with a sorter function and an empty list to hold player records [1]. The sorter function is used to sort the records based on the number of turns taken by each player.
    
    def __init__(self, sorter):
        
        """Stores the sorter function and creates an empty list to hold player records"""
        
        # [1] Initialize the Leaderboard class with a sorter function and an empty list to hold player records.
        
        self.entries = []
        self.sorter = sorter

    # This function checks if a new record is valid before adding it to the leaderboard. It checks if the record source is human [1] and if the record has valid initials and turns taken. If the record is valid it is added to the end of the leaderboard entries list so that same turn records are sorted by timestamp [2]. The function returns true if the record was added successfully or false if the record was not added.

    def addResult(self, record):
        
        """Adds a new record to the end of the leaderboard list and returns true if the record was added successfully or false if the record was not added"""
        
        # [1] Check if the record is valid before adding it to the leaderboard.
        
        if record.get("source") != "human":
            return False 
        
        # [2] Check if the record has valid initials and turns taken before adding it to the leaderboard. If record does have valid initials and turns taken it is added to the end of the leaderboard entries list so that same turn records are sorted by timestamp. 
        
        if not record.get("initials") or record.get("turns", 0) < 1:
            return False
        self.entries.append(record) 
        return True
    
    # This function returns a new list of records sorted by the number of turns taken with the fewest turns first [1]. It uses the provided sorter function to sort the records based on the number of turns taken by each player.
    
    def getRanked(self):
        
        """Returns a new list with the fewest turns first"""
        
        # [1] Return a new list of records sorted by the number of turns taken using the provided sorter function.
        
        return self.sorter.orderItems(self.entries, getTurns)
    
    # This function gets the ranked list of records and then it returns the top n records from that list [1]. It uses the getRanked function to retrieve the ranked list of records and then returns the top n records from that list.
    
    def getTop(self, n):
        
        """Returns a new list with the top n records with the fewest turns first"""
        
        # [1] It uses the getRanked function to retrieve the ranked list of records and then returns the top n records from that list.
        
        ranked = self.getRanked()
        return ranked[:n]
    
    # This function adds every saved record to the leaderboard list while addResult still checks for valid records [1]. It iterates through each saved record and adds it to the leaderboard using addResult to ensure validity.
    
    def loadEntries(self, saved):
        
        """Adds every saved record to the leaderboard list while addResult still checks for valid records"""
        
        # [1] Iterates through each saved record and adds it to the leaderboard using addResult to ensure validity.
        
        for record in saved:
            self.addResult(record)
