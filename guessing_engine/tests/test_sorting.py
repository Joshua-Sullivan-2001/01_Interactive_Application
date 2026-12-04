# test_sorting.py: tests the sorting functionality for the leaderboard and other components

# This test module is designed to test the insertionSorter and mergeSorter classes and the getSorter function from the sorting module. It checks that both sorting algorithms handle empty lists, single items, sorted lists, reversed lists and duplicates, that they do not change the original list, that they sort records by turns and keep ties in their original order and that they always give the same answer. It also checks that the base Sorter class cannot sort on its own.

# TODO: add Doxygen-style comments to this module "test_sorting.py".
# TODO: run every test against every sorter in the getSorter registry automatically, so new algorithms are tested without editing bothSorters.
# TODO: add property-based tests with the hypothesis library that check random lists come out sorted, stable and the same length.
# TODO: add tests for larger inputs and for lists where most of the items are tied.
# TODO: add tests for the descending order option and custom key functions once they are added.
# TODO: use pytest.raises in testBaseSorterCannotSort instead of the manual try and except.

# Import the Sorter base class, the insertionSorter and mergeSorter classes and the getSorter function from the sorting module [1] and the getTurns function from the leaderboard module to be used as a key when sorting records [2].

from engine.sorting import Sorter, insertionSorter, mergeSorter, getSorter # [1]
from engine.leaderboard import getTurns # [2]

# This function is a simple key function used when sorting plain numbers. It returns the item itself so the number is used as its own sort key [1].

def justTheNumber(item):

    """This function is used as a key for sorting numbers. It simply returns the item itself."""

    # [1] Return the item itself so the sorters compare the numbers directly.

    return item


# This function checks if a list of items is in order using the given key function. It loops through the list starting from the second item [1] and returns False as soon as it finds an item that is bigger than the one after it [2]. If it gets to the end without finding one it returns True [3].

def isInOrder(items, key):

    """This function checks if the given list of items is in order based on the provided key function."""

    # [1] Loop through the list starting from the second item so each item can be compared with the one before it.

    for i in range(1, len(items)):

        # [2] If the key of the previous item is greater than the key of the current item the list is not in order so return False.

        if key(items[i - 1]) > key(items[i]):
            return False

    # [3] If the loop finishes without finding an item out of place the list is in order so return True.

    return True


# This function returns a list holding one insertionSorter and one mergeSorter so each test can loop through both sorting algorithms and check them the same way [1].

def bothSorters():

    """This function returns a list containing instances of both the insertionSorter and mergeSorter classes. It is used to test both sorting algorithms in the test cases."""

    # [1] Return a list holding a new insertionSorter and a new mergeSorter.

    return [insertionSorter(), mergeSorter()]

# The TestSorting class holds the tests for the sorting algorithms. It tests empty lists, single items, already sorted lists, reversed lists, duplicates and sorting records by turns. It also checks that both sorters give the same answer, that the base Sorter class raises a NotImplementedError and that getSorter returns the right sorter.

class TestSorting:

    """This class contains test cases to validate the sorting functionality of the Sorter classes and their behavior with different types of input data. It tests various scenarios including empty lists, single items, already sorted lists, reversed lists, duplicates and sorting records by turns. It also checks that both sorting algorithms give the same result and that the base Sorter class raises a NotImplementedError when its orderItems method is called."""

    # This test checks that both sorters return an empty list when given an empty list. It loops through both sorters [1] and checks the result is empty [2].

    def testEmptyList(self):

        """This test case checks the behavior of the sorting algorithms when given an empty list as input. It ensures that both sorting algorithms return an empty list when provided with an empty input list confirming that they handle this edge case correctly."""

        # [1] Loop through the insertion sorter and the merge sorter.

        for sorter in bothSorters():

            # [2] Sort an empty list and check the result is still an empty list.

            assert sorter.orderItems([], justTheNumber) == [], "An empty list should stay empty."

    # This test checks that both sorters return a list with one item unchanged. It loops through both sorters [1] and checks a list holding only 7 stays the same [2].

    def testSingleItem(self):

        """This test case checks the behavior of the sorting algorithms when given a list containing a single item as input. It ensures that both sorting algorithms return the same single item in a list when provided with a list containing one item confirming that they handle this edge case correctly."""

        # [1] Loop through the insertion sorter and the merge sorter.

        for sorter in bothSorters():

            # [2] Sort a list holding only the number 7 and check the result is still a list holding only 7.

            assert sorter.orderItems([7], justTheNumber) == [7], "A single item should stay as it is."

    # This test checks that both sorters leave a list that is already sorted in the same order. It loops through both sorters [1] and checks a sorted list stays sorted [2].

    def testAlreadySorted(self):

        """This test case checks the behavior of the sorting algorithms when given a list that is already sorted in ascending order as input. It ensures that both sorting algorithms return the same sorted list when provided with an already sorted list confirming that they handle this case correctly and do not alter the order of the items."""

        # [1] Loop through the insertion sorter and the merge sorter.

        for sorter in bothSorters():

            # [2] Sort the list 1 to 5 which is already in order and check the result is the same list.

            assert sorter.orderItems([1, 2, 3, 4, 5], justTheNumber) == [1, 2, 3, 4, 5], "A sorted list should stay sorted."

    # This test checks that both sorters can put a reversed list into order. It loops through both sorters [1] and checks a list from 5 down to 1 comes back from 1 up to 5 [2].

    def testReversed(self):

        """This test case checks the behavior of the sorting algorithms when given a list that is sorted in descending order (reversed) as input. It ensures that both sorting algorithms return the same sorted list in ascending order when provided with a reversed list confirming that they handle this case correctly and can sort the items into the correct order."""

        # [1] Loop through the insertion sorter and the merge sorter.

        for sorter in bothSorters():

            # [2] Sort the list 5 down to 1 and check the result is 1 up to 5. A reversed list is the worst case for insertion sort because every item has to be moved.

            assert sorter.orderItems([5, 4, 3, 2, 1], justTheNumber) == [1, 2, 3, 4, 5], "A reversed list should be put in order."

    # This test checks that both sorters keep every duplicate when sorting. It loops through both sorters [1] and checks a list with repeated numbers is sorted with none of the repeats lost [2].

    def testDuplicates(self):

        """This test case checks the behavior of the sorting algorithms when given a list containing duplicate items as input. It ensures that both sorting algorithms return the same sorted list with all duplicates preserved when provided with a list containing duplicate items confirming that they handle this case correctly and do not remove or alter the duplicates."""

        # [1] Loop through the insertion sorter and the merge sorter.

        for sorter in bothSorters():

            # [2] Sort a list where 3 and 1 both appear twice and check the result is in order with both copies of each number kept.

            assert sorter.orderItems([3, 1, 3, 2, 1], justTheNumber) == [1, 1, 2, 3, 3], "Duplicates should all be kept."

    # This test checks that sorting does not change the original list. It loops through both sorters [1], makes a list [2], sorts it [3] and checks the original list is still in its first order [4].

    def testOriginalListIsNotChanged(self):

        """This test case checks that the original list passed to the sorting algorithms is not modified after sorting. It ensures that both sorting algorithms return a new sorted list and do not alter the original list confirming that they handle this case correctly and maintain the integrity of the input data."""

        # [1] Loop through the insertion sorter and the merge sorter.

        for sorter in bothSorters():

            # [2] Make the original list to be sorted.

            original = [3, 1, 2]

            # [3] Sort the original list using the current sorter.

            sorter.orderItems(original, justTheNumber)

            # [4] Check the original list is still 3, 1, 2 which shows the sorter made a new sorted list instead of changing the one it was given.

            assert original == [3, 1, 2], "The original list should not be changed."

    # This test checks that both sorters can sort records by the number of turns. It makes a list of records out of order [1], loops through both sorters [2], sorts the records using getTurns as the key [3] and checks the records are in order of fewest turns [4].

    def testSortsRecordsByTurns(self):

        """This test case checks the behavior of the sorting algorithms when given a list of records (dictionaries) containing player initials and their corresponding number of turns taken as input. It ensures that both sorting algorithms return the same sorted list of records ordered by the number of turns taken in ascending order when provided with a list of records confirming that they handle this case correctly and can sort complex data structures based on a specific key."""

        # [1] Make a list of three record dictionaries holding the initials and turns of AAA with 9 turns, BBB with 3 turns and CCC with 6 turns.

        records = [{"initials": "AAA", "turns": 9}, {"initials": "BBB", "turns": 3}, {"initials": "CCC", "turns": 6}]

        # [2] Loop through the insertion sorter and the merge sorter.

        for sorter in bothSorters():

            # [3] Sort the records using getTurns as the key so they are ordered by the number of turns.

            ranked = sorter.orderItems(records, getTurns)

            # [4] Check the initials come out as BBB then CCC then AAA because the fewest turns should come first.

            assert [r["initials"] for r in ranked] == ["BBB", "CCC", "AAA"], "Records should be ordered by turns."

    # This test checks that records with the same number of turns keep the order they started in. This is known as a stable sort. It makes a list of records where three are tied [1], loops through both sorters [2], sorts the records [3] and checks the tied records kept their original order [4].

    def testTiesKeepTheirOriginalOrder(self):

        """This test case checks the behavior of the sorting algorithms when given a list of records (dictionaries) containing player initials and their corresponding number of turns taken as input, where some records have the same number of turns taken (ties). It ensures that both sorting algorithms return the same sorted list of records ordered by the number of turns taken in ascending order while preserving the original order of tied records when provided with a list of records containing ties confirming that they handle this case correctly and maintain the stability of the sorting algorithm."""

        # [1] Make a list of four records where AAA, BBB and DDD are all tied on 5 turns and CCC has 2 turns.

        records = [{"initials": "AAA", "turns": 5}, {"initials": "BBB", "turns": 5}, {"initials": "CCC", "turns": 2}, {"initials": "DDD", "turns": 5}]

        # [2] Loop through the insertion sorter and the merge sorter.

        for sorter in bothSorters():

            # [3] Sort the records using getTurns as the key.

            ranked = sorter.orderItems(records, getTurns)

            # [4] Check the order is CCC then AAA then BBB then DDD. CCC is first because it has the fewest turns and the three tied records stay in the same order they were in before sorting.

            assert [r["initials"] for r in ranked] == ["CCC", "AAA", "BBB", "DDD"], "Tied records should keep their original order."

    # This test checks that both sorters give exactly the same answer for a large list of random numbers. It imports the random module and makes a random number generator with a fixed seed [1], fills a list with 300 random numbers [2] and sorts the list with both sorters [3]. It then checks both answers match, the answer is in order and no numbers were lost or added [4].

    def testBothSortersGiveTheSameAnswer(self):

        """This test case checks that both sorting algorithms (insertion sort and merge sort) give the same sorted result when given the same list of random numbers as input. It ensures that both sorting algorithms return the same sorted list when provided with a list of random numbers confirming that they handle this case correctly and produce consistent results across different sorting algorithms."""

        # [1] Import the random module and create a random number generator with a fixed seed of 1. The fixed seed means the same random numbers are made every time the test runs so the test always gives the same result. Then create an empty list to hold the numbers.

        import random
        generator = random.Random(1)
        data = []

        # [2] Loop 300 times adding a random whole number from 1 to 50 to the list each time.

        for _ in range(300):
            data.append(generator.randint(1, 50))

        # [3] Sort the list of random numbers with the insertion sorter and then with the merge sorter and store both results.

        insertionResult = insertionSorter().orderItems(data, justTheNumber)
        mergeResult = mergeSorter().orderItems(data, justTheNumber)

        # [4] Check that both sorters gave the same answer, that the answer is in order using the isInOrder function and that the answer is the same length as the original list so no numbers were lost or added.

        assert insertionResult == mergeResult, "Both sorters should agree."
        assert isInOrder(insertionResult, justTheNumber), "The answer should be in order."
        assert len(insertionResult) == len(data), "No numbers should be lost or added."

    # This test checks that the base Sorter class cannot sort on its own and raises a NotImplementedError. It tries to sort with the base class and sets raised to False if no error happens [1]. If the NotImplementedError is raised it sets raised to True [2]. It then checks the error was raised [3].

    def testBaseSorterCannotSort(self):

        """This test case checks that the base Sorter class raises a NotImplementedError when its orderItems method is called as it is an abstract class and should not be instantiated directly. It ensures that the base Sorter class cannot be used to sort items and that any attempt to do so raises the appropriate exception confirming that the class is designed to be subclassed and that its orderItems method must be implemented in the subclasses."""

        # [1] Try to sort a list holding one item with the base Sorter class. If this works without an error set raised to False because the line after the sort is only reached when no error was raised.

        try:
            Sorter().orderItems([1], justTheNumber)
            raised = False

        # [2] If a NotImplementedError is raised catch it and set raised to True to show the error happened as expected.

        except NotImplementedError:
            raised = True

        # [3] Check that raised is True which confirms the base Sorter class cannot sort on its own and must be used through a child class.

        assert raised, "The base class should raise NotImplementedError."

    # This test checks that getSorter returns the right sorter for the name it is given. It checks that "merge" gives a mergeSorter [1], that "insertion" gives an insertionSorter [2] and that any other name falls back to an insertionSorter [3].

    def testGetSorter(self):

        """This test case checks the behavior of the getSorter function when given different sorting algorithm names as input ensuring that it returns the correct sorter instance based on the provided name. It tests that the function returns an instance of the mergeSorter class when given the name "merge" an instance of the insertionSorter class when given the name "insertion" and defaults to returning an instance of the insertionSorter class for any unknown names confirming that the function handles these cases correctly and returns the appropriate sorter instance based on the provided name."""

        # [1] Check that getSorter("merge") returns a mergeSorter using isinstance which checks what class an object was made from.

        assert isinstance(getSorter("merge"), mergeSorter), "merge should give the merge sorter."

        # [2] Check that getSorter("insertion") returns an insertionSorter.

        assert isinstance(getSorter("insertion"), insertionSorter), "insertion should give the insertion sorter."

        # [3] Check that an unknown name returns an insertionSorter because insertion sort is the default.

        assert isinstance(getSorter("anything else"), insertionSorter), "Unknown names should give the insertion sorter."
