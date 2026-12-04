# test_leaderboard.py: tests the leaderboard functionality and score management

# This test module is designed to test the Leaderboard class and the makeRecord and getTurns functions from the leaderboard module. It checks that records are made correctly, that only good human results are added, that results are ranked with the fewest turns first using both sorting algorithms, that ties keep the earlier result first and that saved records are loaded safely.

# TODO: add Doxygen-style comments to this module "test_leaderboard.py".
# TODO: add a test that a record with turns written as text (such as "5") is refused cleanly instead of raising a TypeError once addResult checks the type.
# TODO: add tests for getTop with 0 and with a negative number.
# TODO: add a test that tied records loaded from storage are ranked by timestamp once the tie-break rule is made explicit.
# TODO: share one parametrized fixture for both sorters with test_sorting.py instead of looping through them inside each test.
# TODO: add tests for separate leaderboards for each difficulty and for the size cap on the all-time leaderboard once they are added.

# Import the Leaderboard class and the makeRecord and getTurns functions from the leaderboard module [1] and the insertionSorter and mergeSorter classes from the sorting module [2].

from engine.leaderboard import Leaderboard, makeRecord, getTurns # [1]
from engine.sorting import insertionSorter, mergeSorter # [2]

# This function makes a human record for the tests. It takes the initials and turns and uses a fixed timestamp by default so the tests do not need to type it out each time [1].

def humanRecord(initials, turns, timestamp = "2026-11-20T10:00:00"):

    """Creates a human record with the given initials, turns and timestamp."""

    # [1] Return a record dictionary made by makeRecord using the given initials, turns and timestamp with the source set to "human".

    return makeRecord(initials, turns, timestamp, "human")


# The TestLeaderboard class holds the tests for the Leaderboard class and the makeRecord and getTurns functions.

class TestLeaderboard:

    """Tests for the Leaderboard class and makeRecord and getTurns."""

    # This test checks that makeRecord creates a record with the right keys and values. It makes a record [1] and checks it matches the expected dictionary [2].

    def testMakeRecord(self):

        """Tests that makeRecord creates a record with the correct structure and values."""

        # [1] Make a record with the initials "ABC", 7 turns, a fixed timestamp and the source set to "human".

        record = makeRecord("ABC", 7, "2026-11-20T10:00:00", "human")

        # [2] Check the record matches a dictionary holding all four values.

        assert record == {"initials": "ABC", "turns": 7, "timestamp": "2026-11-20T10:00:00", "source": "human"}, "The record should hold all four values."

    # This test checks that getTurns returns the number of turns from a record [1].

    def testGetTurns(self):

        """Tests that getTurns retrieves the number of turns from a record."""

        # [1] Make a human record with 7 turns and check that getTurns returns 7.

        assert getTurns(humanRecord("ABC", 7)) == 7, "getTurns should return the turns."

    # This test checks that a new leaderboard starts empty. It creates a new leaderboard [1] and checks that getRanked and getTop both return empty lists [2].

    def testEmptyLeaderboard(self):

        """Tests that a new leaderboard is empty and returns empty lists for ranked and top results."""

        # [1] Create a new leaderboard that uses the insertion sorter.

        board = Leaderboard(insertionSorter())

        # [2] Check that getRanked returns an empty list and that asking for the top 3 also returns an empty list.

        assert board.getRanked() == [], "A new leaderboard should be empty."
        assert board.getTop(3) == [], "The top of an empty leaderboard should be empty."

    # This test checks that a good human result can be added to the leaderboard. It creates a new leaderboard [1], adds a good result and checks it was accepted [2] and checks the result is now stored [3].

    def testAddHumanResult(self):

        """Tests that a valid human result can be added to the leaderboard and is stored correctly."""

        # [1] Create a new leaderboard that uses the insertion sorter.

        board = Leaderboard(insertionSorter())

        # [2] Add a good human record and check addResult returns True to show it was accepted.

        assert board.addResult(humanRecord("ABC", 5)) == True, "A good human result should be added."

        # [3] Check there is now one entry in the leaderboard.

        assert len(board.entries) == 1, "The result should be in the list."

    # This test checks that results from bots are refused and not stored. It creates a new leaderboard [1] and a bot record [2] then checks the bot result was refused [3] and nothing was stored [4].

    def testBotResultsAreRejected(self):

        """Tests that results from bots are rejected and not stored in the leaderboard."""

        # [1] Create a new leaderboard that uses the insertion sorter.

        board = Leaderboard(insertionSorter())

        # [2] Make a record with the source set to "bot" instead of "human".

        botRecord = makeRecord("BOT", 7, "2026-11-20T10:00:00", "bot")

        # [3] Check that addResult returns False to show the bot result was refused.

        assert board.addResult(botRecord) == False, "A bot result should be rejected."

        # [4] Check the entries list is still empty so nothing was stored.

        assert board.entries == [], "Nothing should be stored."

    # This test checks that records with missing or bad data are refused and not stored. It creates a new leaderboard [1] and checks that empty initials, zero turns, negative turns and a record with missing keys are all refused [2]. It then checks nothing was stored [3].

    def testBadRecordsAreRejected(self):

        """Tests that records with missing or invalid data are rejected and not stored in the leaderboard."""

        # [1] Create a new leaderboard that uses the insertion sorter.

        board = Leaderboard(insertionSorter())

        # [2] Try to add a record with empty initials, a record with zero turns, a record with negative turns and a record that is missing its keys. Check that addResult returns False for each one.

        assert board.addResult(humanRecord("", 5)) == False, "Empty initials should be rejected."
        assert board.addResult(humanRecord("ABC", 0)) == False, "Zero turns should be rejected."
        assert board.addResult(humanRecord("ABC", -3)) == False, "Negative turns should be rejected."
        assert board.addResult({"source": "human"}) == False, "A record with missing keys should be rejected."

        # [3] Check the entries list is still empty so none of the bad records were stored.

        assert board.entries == [], "Nothing should be stored."

    # This test checks that the leaderboard ranks the fewest turns first no matter which sorting algorithm is used. It loops through both sorters [1], creates a leaderboard and adds three results out of order [2] then gets the ranked list [3] and checks the results are in order of fewest turns [4].

    def testRankedFewestTurnsFirst(self):

        """Tests that the leaderboard ranks results with the fewest turns first regardless of the sorting algorithm used."""

        # [1] Loop through the insertion sorter and the merge sorter so both sorting algorithms are tested the same way.

        for sorter in (insertionSorter(), mergeSorter()):

            # [2] Create a new leaderboard using the current sorter and add three human records with 9, 3 and 6 turns.

            board = Leaderboard(sorter)
            board.addResult(humanRecord("AAA", 9))
            board.addResult(humanRecord("BBB", 3))
            board.addResult(humanRecord("CCC", 6))

            # [3] Get the ranked list of results from the leaderboard.

            ranked = board.getRanked()

            # [4] Build a list of the initials in ranked order and check it is BBB then CCC then AAA because the fewest turns should come first.

            assert [r["initials"] for r in ranked] == ["BBB", "CCC", "AAA"], "The fewest turns should come first."

    # This test checks that when two results have the same number of turns the earlier one is ranked first. It loops through both sorters [1], creates a leaderboard and adds three results where two are tied [2] then gets the ranked list [3] and checks the earlier tied result comes first [4].

    def testTiesKeepTheEarlierResultFirst(self):

        """Tests that when results have the same number of turns the earlier result is ranked first."""

        # [1] Loop through the insertion sorter and the merge sorter so both sorting algorithms are tested the same way.

        for sorter in (insertionSorter(), mergeSorter()):

            # [2] Create a new leaderboard using the current sorter. Add AAA and BBB with 4 turns each where AAA has the earlier timestamp and then add CCC with 2 turns and the latest timestamp.

            board = Leaderboard(sorter)
            board.addResult(humanRecord("AAA", 4, "2026-11-20T10:00:00"))
            board.addResult(humanRecord("BBB", 4, "2026-11-20T10:05:00"))
            board.addResult(humanRecord("CCC", 2, "2026-11-20T10:10:00"))

            # [3] Get the ranked list of results from the leaderboard.

            ranked = board.getRanked()

            # [4] Check the order is CCC then AAA then BBB. CCC is first because it has the fewest turns and AAA comes before BBB because it was the earlier of the two tied results.

            assert [r["initials"] for r in ranked] == ["CCC", "AAA", "BBB"], "The earlier tied result should rank first."

    # This test checks that calling getRanked does not change the order of the entries stored in the leaderboard. It creates a leaderboard and adds two results [1], calls getRanked [2] and checks the stored entries are still in the order they were added [3].

    def testGetRankedDoesNotChangeEntries(self):

        """Tests that calling getRanked does not change the order of the stored entries in the leaderboard."""

        # [1] Create a new leaderboard that uses the insertion sorter and add AAA with 9 turns and then BBB with 3 turns.

        board = Leaderboard(insertionSorter())
        board.addResult(humanRecord("AAA", 9))
        board.addResult(humanRecord("BBB", 3))

        # [2] Call getRanked to make the leaderboard sort the results.

        board.getRanked()

        # [3] Check the stored entries are still AAA then BBB which shows getRanked made a sorted copy and did not change the original list.

        assert [r["initials"] for r in board.entries] == ["AAA", "BBB"], "The stored order should not change."

    # This test checks that getTop returns the best results and copes with being asked for more results than there are. It creates a leaderboard and adds three results [1], checks getTop(2) gives the best two [2] and checks asking for 10 gives all three [3].

    def testGetTop(self):

        """Tests that getTop returns the best n results and handles cases where n is larger than the number of entries in the leaderboard."""

        # [1] Create a new leaderboard that uses the merge sorter and add three human records with 9, 3 and 6 turns.

        board = Leaderboard(mergeSorter())
        board.addResult(humanRecord("AAA", 9))
        board.addResult(humanRecord("BBB", 3))
        board.addResult(humanRecord("CCC", 6))

        # [2] Check that getTop(2) returns BBB then CCC because they are the best two results.

        assert [r["initials"] for r in board.getTop(2)] == ["BBB", "CCC"], "getTop(2) should give the best two."

        # [3] Check that asking for the top 10 returns all 3 results because there are only 3 in the leaderboard.

        assert len(board.getTop(10)) == 3, "Asking for more than there are should give them all."

    # This test checks that loadEntries only adds good records and skips bad ones. It creates a new leaderboard [1] and a list of saved records with good and bad ones mixed together [2]. It then loads the list [3] and checks only the good records were added [4].

    def testLoadEntriesKeepsOnlyGoodRecords(self):

        """Tests that loadEntries only adds valid records to the leaderboard and skips invalid ones."""

        # [1] Create a new leaderboard that uses the insertion sorter.

        board = Leaderboard(insertionSorter())

        # [2] Make a list of saved records holding a good human record, a bot record, a human record with empty initials and another good human record.

        saved = [humanRecord("AAA", 5), makeRecord("BOT", 3, "2026-11-20T10:00:00", "bot"), humanRecord("", 4), humanRecord("BBB", 2)]

        # [3] Load the list of saved records into the leaderboard.

        board.loadEntries(saved)

        # [4] Check that only AAA and BBB were loaded because the bot record and the record with empty initials should be skipped.

        assert [r["initials"] for r in board.entries] == ["AAA", "BBB"], "Only the good records should be loaded."
