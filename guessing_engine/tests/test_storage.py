# test_storage.py: tests the storage functionality for saving and loading game data

# This test module is designed to test the Storage class from the storage module. It checks that missing, empty and broken history files are handled safely, that bad entries are skipped and reported, that saving and loading work together and that saving overwrites old data, creates missing folders and fails safely. It also tests clearing the leaderboard, converting entries to raw text and writing timestamped lines to a log file.

# TODO: add Doxygen-style comments to this module "test_storage.py".
# TODO: add a test that logEvent fails safely and records a problem when the log path cannot be written.
# TODO: add a test for a history file that exists but cannot be read, which covers the OSError path in loadLeaderboardData.
# TODO: add a test that a broken history.json is backed up rather than overwritten once that fix is added.
# TODO: add a test that initials using non-English letters survive a save and load round trip.
# TODO: add tests for log levels, log rotation and file locking once they are added.

# Import the os module to check if a file exists [1], the json module to turn Python data into JSON text [2] and the Storage class from the storage module [3].

import os # [1]
import json # [2]
from engine.storage import Storage # [3]

# This function makes a good leaderboard entry for the tests. It takes the initials and turns with default values and uses a fixed timestamp so the tests do not need to type out a full entry each time [1].

def goodEntry(initials = "ABC", turns = 5):

    """Return a valid leaderboard entry with the given initials and turns and a fixed timestamp for testing purposes."""

    # [1] Return a dictionary holding the given initials and turns and a fixed timestamp.

    return {"initials": initials, "turns": turns, "timestamp": "2026-11-20T10:00:00"}


# The TestStorage class holds the tests for the Storage class. Many of the tests use the tmp_path argument which is a fresh empty folder that pytest makes for each test and removes afterwards so the tests never touch the real history file.

class TestStorage:

    """A class to test the Storage class functionality for saving and loading leaderboard data and logging events."""

    # This test checks that a missing history file gives an empty list and no problems because this is what happens the first time the game is run. It creates a Storage object pointing at a file that does not exist [1] and checks loading gives an empty list with no problems [2].

    def testMissingFileGivesEmptyList(self, tmp_path):

        """Test that a missing history file results in an empty list and no problems simulating a first run scenario."""

        # [1] Create a Storage object with a path to a history file that does not exist in the temporary folder.

        storage = Storage(str(tmp_path / "history.json"))

        # [2] Check that loading the leaderboard data gives an empty list and that no problems were reported because a first run is not a problem.

        assert storage.loadLeaderboardData() == [], "A missing file should give an empty list."
        assert storage.problems == [], "A first run is not a problem."

    # This test checks that a history file holding only whitespace gives an empty list. It creates the path for the file [1], writes only whitespace to it [2], creates a Storage object for it [3] and checks loading gives an empty list [4].

    def testEmptyFileGivesEmptyList(self, tmp_path):

        """Test that an empty history file results in an empty list simulating a first run scenario."""

        # [1] Create a path for the history file in the temporary folder.

        path = tmp_path / "history.json"

        # [2] Write only spaces and a new line to the file to act like a blank file.

        path.write_text("   \n", encoding = "utf-8")

        # [3] Create a Storage object with the path to the blank history file.

        storage = Storage(str(path))

        # [4] Check that loading the leaderboard data gives an empty list.

        assert storage.loadLeaderboardData() == [], "A blank file should give an empty list."

    # This test checks that a history file with broken JSON gives an empty list and one problem without crashing. It creates the path for the file [1], writes broken JSON to it [2], creates a Storage object for it [3] and checks loading gives an empty list with one problem reported [4].

    def testBrokenJsonGivesEmptyListAndAProblem(self, tmp_path):

        """Test that a file with invalid JSON results in an empty list and a reported problem without crashing the program."""

        # [1] Create a path for the history file in the temporary folder.

        path = tmp_path / "history.json"

        # [2] Write text that is not valid JSON to the file to act like a broken file.

        path.write_text("{ not json", encoding = "utf-8")

        # [3] Create a Storage object with the path to the broken history file.

        storage = Storage(str(path))

        # [4] Check that loading the leaderboard data gives an empty list and that one problem was reported.

        assert storage.loadLeaderboardData() == [], "A broken file should give an empty list."
        assert len(storage.problems) == 1, "One problem should be reported."

    # This test checks that a history file holding valid JSON that is not a list gives an empty list and a problem. It creates the path for the file [1], writes a JSON dictionary to it [2], creates a Storage object for it [3] and checks loading gives an empty list with a problem saying the data is not a list [4].

    def testJsonThatIsNotAListGivesAProblem(self, tmp_path):

        """Test that a file with valid JSON that is not a list results in an empty list and a reported problem without crashing the program."""

        # [1] Create a path for the history file in the temporary folder.

        path = tmp_path / "history.json"

        # [2] Write a JSON dictionary to the file. This is valid JSON but it is the wrong shape because the leaderboard should be a list.

        path.write_text(json.dumps({"initials": "ABC"}), encoding = "utf-8")

        # [3] Create a Storage object with the path to the history file.

        storage = Storage(str(path))

        # [4] Check that loading the leaderboard data gives an empty list and that the problem says the data is not a list.

        assert storage.loadLeaderboardData() == [], "The wrong shape should give an empty list."
        assert storage.problems == ["Data is not a list."], "The problem should say it is not a list."

    # This test checks that bad entries in the history file are skipped and reported while the good entries still load. It creates the path for the file [1], makes a list of good and bad entries mixed together [2] and writes it to the file [3]. It then creates a Storage object [4], loads the data [5] and checks only the good entries loaded and each bad entry was reported [6].

    def testBadEntriesAreSkipped(self, tmp_path):

        """Test that bad entries in the leaderboard data are skipped and reported while good entries are still loaded correctly."""

        # [1] Create a path for the history file in the temporary folder.

        path = tmp_path / "history.json"

        # [2] Make a list holding a good entry for AAA, a bad entry for BBB that is missing its turns and timestamp, a piece of text that is not an entry at all and a good entry for CCC.

        mixed = [goodEntry("AAA", 3), {"initials": "BBB"}, "text", goodEntry("CCC", 9)]

        # [3] Write the mixed list to the history file as JSON.

        path.write_text(json.dumps(mixed), encoding = "utf-8")

        # [4] Create a Storage object with the path to the history file.

        storage = Storage(str(path))

        # [5] Load the leaderboard data from the history file.

        loaded = storage.loadLeaderboardData()

        # [6] Check that only AAA and CCC were loaded and that two problems were reported for the two bad entries.

        assert [e["initials"] for e in loaded] == ["AAA", "CCC"], "Only the good entries should load."
        assert len(storage.problems) == 2, "Each bad entry should be reported."

    # This test checks that the isGoodEntry function can tell good entries from bad ones. It creates a Storage object [1], checks a complete entry is good [2] and checks an entry missing its timestamp, an entry with turns as text and a list are all bad [3].

    def testIsGoodEntry(self):

        """Test that the isGoodEntry method correctly identifies valid and invalid leaderboard entries based on the presence of required fields and their types."""

        # [1] Create a Storage object with a made up filename because isGoodEntry does not use the file.

        storage = Storage("unused.json")

        # [2] Check that a complete entry with initials, turns and a timestamp is good.

        assert storage.isGoodEntry(goodEntry()) == True, "A complete entry is good."

        # [3] Check that an entry missing its timestamp is bad, that an entry with turns written as text is bad and that a list is bad because it is not an entry at all.

        assert storage.isGoodEntry({"initials": "ABC", "turns": 5}) == False, "A missing timestamp is bad."
        assert storage.isGoodEntry({"initials": "ABC", "turns": "5", "timestamp": "x"}) == False, "Turns as text is bad."
        assert storage.isGoodEntry([1, 2, 3]) == False, "A list is not an entry."

    # This test checks that data which is saved and then loaded comes back the same. It creates a Storage object [1] and a list of good entries [2]. It then checks the save works [3] and that loading gives back the same entries [4].

    def testSaveAndLoadRoundTrip(self, tmp_path):

        """Test that saving and loading leaderboard data results in the same entries being returned confirming that the save and load methods work correctly together."""

        # [1] Create a Storage object with a path to a history file in the temporary folder.

        storage = Storage(str(tmp_path / "history.json"))

        # [2] Make a list of two good entries to save.

        entries = [goodEntry("AAA", 3), goodEntry("BBB", 8)]

        # [3] Save the entries and check saveLeaderboardData returns True to show the save worked.

        assert storage.saveLeaderboardData(entries) == True, "A good save should return True."

        # [4] Load the leaderboard data and check it matches the entries that were saved.

        assert storage.loadLeaderboardData() == entries, "The loaded entries should match the saved ones."

    # This test checks that saving new data replaces the old data instead of adding to it. It creates a Storage object [1], saves one entry and then saves a different entry [2] and checks only the second entry is left [3].

    def testSaveOverwritesOldData(self, tmp_path):

        """Test that saving new leaderboard data overwrites old data instead of appending to it ensuring that only the most recent save is retained in the history file."""

        # [1] Create a Storage object with a path to a history file in the temporary folder.

        storage = Storage(str(tmp_path / "history.json"))

        # [2] Save an entry for AAA and then save an entry for BBB which should replace it.

        storage.saveLeaderboardData([goodEntry("AAA", 3)])
        storage.saveLeaderboardData([goodEntry("BBB", 8)])

        # [3] Load the leaderboard data and check only BBB is left because the second save should overwrite the first.

        assert [e["initials"] for e in storage.loadLeaderboardData()] == ["BBB"], "Only the second save should remain."

    # This test checks that saving creates the folder if it does not exist and does not leave a temporary file behind. It creates a path inside a folder that does not exist yet [1] and a Storage object for it [2]. It then checks the save works [3], the history file now exists [4] and the temporary file was removed [5].

    def testSaveCreatesTheFolderAndLeavesNoTempFile(self, tmp_path):

        """Test that saving leaderboard data creates the necessary folder if it does not exist and does not leave behind any temporary files after the save operation."""

        # [1] Create a path for the history file inside a data folder that does not exist yet in the temporary folder.

        path = tmp_path / "data" / "history.json"

        # [2] Create a Storage object with the path to the history file.

        storage = Storage(str(path))

        # [3] Save a good entry and check saveLeaderboardData returns True to show the save worked.

        assert storage.saveLeaderboardData([goodEntry()]) == True, "The save should work."

        # [4] Check the history file now exists which shows the missing data folder was created.

        assert path.exists(), "The history file should exist."

        # [5] Check there is no file with a .tmp ending left behind which shows the save cleaned up its temporary file.

        assert not os.path.exists(str(path) + ".tmp"), "The temporary file should be gone."

    # This test checks that trying to save something that is not a list is refused and nothing is written. It creates the path for the file [1] and a Storage object for it [2]. It then checks saving some text is refused [3] and that no file was written [4].

    def testSaveRejectsANonList(self, tmp_path):

        """Test that saving something that is not a list returns False and does not write anything to the history file ensuring that only valid leaderboard data is accepted."""

        # [1] Create a path for the history file in the temporary folder.

        path = tmp_path / "history.json"

        # [2] Create a Storage object with the path to the history file.

        storage = Storage(str(path))

        # [3] Try to save the text "not a list" and check saveLeaderboardData returns False to show it was refused.

        assert storage.saveLeaderboardData("not a list") == False, "A non list should be refused."

        # [4] Check the history file does not exist which shows nothing was written.

        assert not path.exists(), "Nothing should be written."

    # This test checks that a save which cannot be written fails safely and reports a problem. It makes a file called blocker [1] and creates a Storage object with a path that goes inside that file [2]. Because a file cannot hold other files the save will fail. It then checks the save returned False [3] and the problem was reported [4].

    def testSaveFailureReturnsFalse(self, tmp_path):

        """Test that a save operation that cannot be written returns False and reports a problem ensuring that the Storage class handles write failures gracefully."""

        # [1] Create a path called blocker in the temporary folder and write some text to it so it becomes a file instead of a folder.

        blocker = tmp_path / "blocker"
        blocker.write_text("x", encoding = "utf-8")

        # [2] Create a Storage object with a path that puts history.json inside the blocker file. This cannot work because a file cannot hold other files.

        storage = Storage(str(blocker / "history.json"))

        # [3] Try to save a good entry and check saveLeaderboardData returns False to show the save failed safely without crashing.

        assert storage.saveLeaderboardData([goodEntry()]) == False, "The save should fail safely."

        # [4] Check the problems list holds a message saying the leaderboard data failed to save.

        assert storage.problems == ["Failed to save leaderboard data."], "The problem should be reported."

    # This test checks that clearing the leaderboard leaves an empty list in the history file. It creates a Storage object [1], saves an entry so there is something to clear [2], clears the data [3] and checks loading gives an empty list [4].

    def testClearLeavesAnEmptyList(self, tmp_path):

        """Test that clearing the leaderboard data results in an empty list being saved to the history file ensuring that the clear operation works correctly."""

        # [1] Create a Storage object with a path to a history file in the temporary folder.

        storage = Storage(str(tmp_path / "history.json"))

        # [2] Save a good entry so there is data in the file to clear.

        storage.saveLeaderboardData([goodEntry()])

        # [3] Clear the leaderboard data using clearLeaderboardData.

        storage.clearLeaderboardData()

        # [4] Load the leaderboard data and check it is an empty list.

        assert storage.loadLeaderboardData() == [], "After clearing the list should be empty."

    # This test checks that convertToRawText turns a list of entries into text with one entry on each line. It creates a Storage object [1], converts two entries to text [2] and checks the text is laid out correctly [3]. It also checks an empty list gives empty text [4].

    def testConvertToRawText(self):

        """Test that the convertToRawText method correctly converts a list of leaderboard entries into a formatted string representation with each entry on a separate line."""

        # [1] Create a Storage object with a made up filename because convertToRawText does not use the file.

        storage = Storage("unused.json")

        # [2] Convert two good entries for AAA and BBB into text.

        text = storage.convertToRawText([goodEntry("AAA", 3), goodEntry("BBB", 8)])

        # [3] Check the text has one line for each entry showing the initials, turns and timestamp with a new line character (\n) between the two lines.

        assert text == "AAA - 3 turns - 2026-11-20T10:00:00\nBBB - 8 turns - 2026-11-20T10:00:00", "Each entry should be one line."

        # [4] Check that converting an empty list gives an empty string.

        assert storage.convertToRawText([]) == "", "No entries should give empty text."

    # This test checks that logEvent writes each event to the log file on its own line with a timestamp in front. It creates a path inside a logs folder that does not exist yet [1] and a Storage object for it [2]. It logs two events [3], reads the log file back line by line [4] and checks there are two lines and each one has a timestamp followed by the right text [5].

    def testLogEventWritesATimestampedLine(self, tmp_path):

        """Test that the logEvent method correctly writes a timestamped line to the log file with each event being recorded on a separate line."""

        # [1] Create a path for the log file inside a logs folder that does not exist yet in the temporary folder.

        path = tmp_path / "logs" / "game.log"

        # [2] Create a Storage object with the path to the log file.

        logger = Storage(str(path))

        # [3] Log two events which should each write a timestamped line to the log file.

        logger.logEvent("First event")
        logger.logEvent("Second event")

        # [4] Read the log file and split it into a list of lines using splitlines.

        lines = path.read_text(encoding = "utf-8").splitlines()

        # [5] Check there are two lines, that the first line starts with the "[" of the timestamp and ends with the first event text and that the second line ends with the second event text.

        assert len(lines) == 2, "There should be two lines."
        assert lines[0].startswith("[") and lines[0].endswith("] First event"), "The line should be a timestamp then the text."
        assert lines[1].endswith("] Second event"), "The second event should be on the second line."
