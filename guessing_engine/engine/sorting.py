# sorting.py: sorts lists by key using insertion sort or merge sort. No using .sort or sorted() functions.

# This module script provides a base class for sorting algorithms and two specific implementations: insertion sort and merge sort. It also includes a function to retrieve the appropriate sorter based on a given name.

# TODO: add Doxygen-style comments to this module "sorting.py".
# TODO: rename insertionSorter and mergeSorter to InsertionSorter and MergeSorter to follow the PEP 8 naming style for classes.
# TODO: replace the if statement in getSorter with a dictionary of available sorters so new algorithms can be added in one place and listed for the user.
# TODO: make getSorter report unknown names instead of silently returning insertion sort.
# TODO: add a terminal option that lets the user choose a sorting algorithm from the list of available ones.
# TODO: add more sorting algorithms such as quicksort, heapsort, selection sort and bubble sort.
# TODO: add a counting sort, since turns are small whole numbers, which can sort the leaderboard in linear time.
# TODO: add a bottom-up (non-recursive) merge sort that avoids making a new list slice at every level of recursion.
# TODO: add a sorter that wraps Python's built-in sorted() to use as a baseline in the timing comparison. The no built-in sorting rule came from the uni brief and does not apply to the personal project.
# TODO: let users choose the key function and the sort order (ascending or descending).
# TODO: add a function that shows each step of a sort for teaching purposes.

# The Sorter base class defines a method orderItems that must be implemented by subclasses.

class Sorter:
    
    """Base class for sorting algorithms"""

    # This function is intended to be overridden by subclasses that implement specific sorting algorithms. It raises a NotImplementedError to indicate that subclasses should provide their own implementation of this method [1].
    
    def orderItems(self, items, key):

        """Sorts a list of items based on a specified key called by child classes"""
        
        # [1] The orderItems method is defined in the Sorter base class but does not provide an implementation. Instead it raises a NotImplementedError to indicate that subclasses should provide their own implementation of this method. This design enforces that any subclass of Sorter must implement the orderItems method to define how the sorting should be performed based on the specified key.
        
        raise NotImplementedError("Subclasses should implement this method.")

# The InsertionSorter class implements the insertion sort algorithm, which is a simple sorting algorithm that builds the final sorted list one item at a time. It is much less efficient on large lists than more advanced algorithms such as quicksort, heapsort or merge sort.

class insertionSorter(Sorter):

    """Implements the insertion sort algorithm"""

    # This function creates a copy of the input list to avoid modifying the original list during sorting. It then starts an index at 1 for the current element to be inserted into the sorted portion of the list [1]. The function loops through the list starting from the second element (index 1) to the end of the list. For each element it stores it in a variable called current and initializes an index j to point to the last element in the sorted portion of the list (which is initially the element just before the current element) [2]. 
    # It then loops through the sorted portion of the list (from the last element to the first) and compares the current element with each element in the sorted portion using the specified key function. If the current element is smaller than the compared element it shifts the compared element to the right to make space for the current element. This process continues until the correct position for the current element is found [3]. Finally it inserts the current element into its correct position in the sorted portion of the list and increments the index to move to the next element in the list for sorting [4]. After all elements have been processed and inserted into their correct positions it returns the sorted list [5].
    
    def orderItems(self, items, key):

        """Sorts a list of items using insertion sort"""

        # [1] Create a copy of the input list to avoid modifying the original list during sorting. Then start an index at 1 to iterate through the list starting from the second element (index 1) to the end of the list.
        
        result = list(items) 
        i = 1
        
        # [2] Loop through the list starting from the second element (index 1) to the end of the list. For each element store it in a variable called current and initialize an index j to point to the last element in the sorted portion of the list (which is initially the element just before the current element).
        
        while i < len(result):
            current = result[i]
            j = i - 1
        
            # [3] Loop through the sorted portion of the list (from the last element to the first) and compare the current element with each element in the sorted portion using the specified key function. If the current element is smaller than the compared element shift the compared element to the right to make space for the current element. Continue this process until the correct position for the current element is found.
        
            while j >= 0 and key(result[j]) > key(current):
                result[j + 1] = result[j] 
                j -= 1 
            
            # [4] Insert the current element into its correct position in the sorted portion of the list and increment the index to move to the next element in the list for sorting.
            
            result[j + 1] = current 
            i += 1
        
        # [5] Return the sorted list after all elements have been processed and inserted into their correct positions.
        
        return result

# The mergeSorter class implements the merge sort algorithm, which is a divide-and-conquer sorting algorithm that divides the input list into two halves recursively sorts each half and then merges the two sorted halves back together. It is more efficient than insertion sort for larger lists.

class mergeSorter(Sorter):
    
    """Implements the merge sort algorithm"""

    # This function checks if the input list has one or zero elements. If it does it returns a copy of the list since it is already sorted. This is the base case for the recursive merge sort algorithm [1]. It then finds the middle index of the list to divide it into two halves and recursively sorts the left half of the list using merge sort and recursively sorts the right half of the list using merge sort [2]. Finally it merges the two sorted halves into a single sorted list using the merge function [3].

    def orderItems(self, items, key):

        """Sorts a list of items using merge sort"""
    
        # [1] Check if the input list has one or zero elements. If it does return a copy of the list since it is already sorted. This is the base case for the recursive merge sort algorithm.
    
        if len(items) <= 1:
            return list(items)
        
        # [2] Find the middle index of the list to divide it into two halves. Recursively sort the left half of the list using merge sort and recursively sort the right half of the list using merge sort. This is done by calling the orderItems method on each half of the list.
        
        middle = len(items) // 2 
        left = self.orderItems(items[:middle], key) 
        right = self.orderItems(items[middle:], key)

        # [3] Merge the two sorted halves into a single sorted list using the merge function. This is done by calling the merge method with the two sorted halves and the specified key function.

        return self.merge(left, right, key)

    # This function merges two sorted lists into a single sorted list based on a specified key. It initializes an empty list to hold the merged result and two indices to keep track of the current elements being compared in the left and right lists [1]. It loops through both lists [2] and compares the current elements using the specified key function. If the current element from the left list is less than or equal to the current element from the right list it appends it to the merged list and increments the index for the left list [3]. Otherwise it appends the current element from the right list to the merged list and increments the index for the right list [4]. After one of the lists has been fully traversed it appends any remaining elements from either list to the merged list [5]. Finally it returns the merged list which is now sorted based on the specified key function [6].

    def merge(self, left, right, key):

        """Merges two sorted lists into a single sorted list"""
    
        # [1] Initialize an empty list to hold the merged result of the two sorted lists. Initialize the index for the left list to keep track of the current element being compared. Initialize the index for the right list to keep track of the current element being compared.
    
        merged = []
        i = 0 
        j = 0
        
        # [2] While there are still elements in both the left and right lists to be compared loop through the elements of both lists and compare them using the specified key function.
        
        while i < len(left) and j < len(right):
            
            # [3] If the current element from the left list is less than or equal to the current element from the right list append it to the merged list and increment the index for the left list to move to the next element for comparison.
            
            if key(left[i]) <= key(right[j]):
                merged.append(left[i])
                i += 1
            
            # [4] If the current element from the right list is less than the current element from the left list append it to the merged list and increment the index for the right list to move to the next element for comparison.
            
            else:
                merged.append(right[j])
                j += 1
        
        # [5] If there are any remaining elements in either the left or right list append them to the merged list.
        
        merged.extend(left[i:])
        merged.extend(right[j:])
        
        # [6] Return the merged list which is now sorted based on the specified key function.
        
        return merged

# This function returns an instance of the specified sorter class based on the name provided. If the name is "merge" it returns an instance of MergeSorter otherwise it returns an instance of InsertionSorter.

def getSorter(name):
    
    """Returns an instance of the specified sorter class based on the name"""
    
    # [1] Check if the name provided is "merge". If it is return an instance of MergeSorter. Otherwise return an instance of InsertionSorter for any other name (default behavior).
    
    if name == "merge": # If the name provided is "merge" return an instance of MergeSorter
        return mergeSorter() # Return an instance of MergeSorter
    return insertionSorter() # Return an instance of InsertionSorter for any other name (default behavior)
