"""
    Searching
    Searching: Sequential search, Binary search, Analysis of Sequential and Binary search. Dry run to identify best, worst and average cases. Implementation of searching techniques in Python.
"""
"""
    Searching is the process of finding the elemnet in a list or array. Two Common techniques are:
    1) Sequential Search (Linear Search)
    How it works:
        Check each element in the list on by one.
        If a match is found, return the index.
        If no match is found, return -1.

    Best Case: Element is a the beginning - 1 comparison
    Worst Case: Element is at the end or not present - n comparisons
    Average case: About n/2 comparisons                            
"""
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Eample
arr = [5, 3, 7, 1, 9]
target = 7
result = linear_search(arr, target)
print("Found at index:" if result != -1 else "Not Found", result)

"""
    Dry Run:
    Search for 7 in [5, 3, 7, 1, 9]
    Step        Element Checked Match
    1   5       X
    2   3       X
    3   7       -Found at index 2
"""

"""
    2) Binary Search
    Pre-requiste: List must Be sorted
    How it works:
        Repeated divide the list in half.
        Compare the middle element with the target.
        Continue in the half where the element may exist.

    Time Complexity:
        Best Case: 1 comparisons (middle is match)
        Worst Case: log(n) comparisons
        Average Case: log(n) comparisons
"""
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return - 1

# Eaxmple
arr = [1, 3, 5, 7, 9]
target = 7
result = binary_search(arr, target)
print("Found at index:" if result != -1 else "Not Found", result)

"""
    Dry Run:
    Seach for 7 in [1, 3, 5, 7, 9]

    Step Low    High    Mid Arr[Mid]    Action
    1   0       4       2   5           Go Right (Low = 3)
    2   3       4       3   7           Found at Index 3
"""

"""
    Comparison Table
    Feature             Linear Search   Binary Search
    List requirement    Unsorted        Must be sorted
    Time Complexity     O(n)            O(log n)
    Implementation      Simple          Requires sorting and logic
    Best Case           O(1)            O(1)
    Worst Case          O(n)            O(log n)
"""