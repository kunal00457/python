"""
    Sorting
    Overview of sorting techniques, Bubble Sort, Selection Sort and Insertion Sort. dry run to identify best,
    worst and average cases. Implementation of sorting techniques in Python.
    Hashing: Hash Functions, Collisions Resolution.
"""

"""
    Overview of Sorting Techniques
    Sorting is arranging data in a specific order (usually ascending or descending).
    1) Bubble Sort
    How it works:
        Repeatedly compare adjacent elemets and swap them if they are in the wrong order.
        Largest elements "Bubble" to the end.

    Time Complexity:
        Best Case: O(n) (already sorted, with optimization)
        Average/Worst Case: O(n^2)

    Dry Run:
    Sort [5, 1, 4]
    Pass    Comparisons                 Result
    1       5>1 - Swap - [1, 5, 4]      [1, 4, 5]
            5>4 - Swap - [1, 4, 5]      
    2       i<4, 4<5 - no swap          Done
"""

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break

arr = [5, 1, 4, 3]
bubble_sort(arr)
print(arr)

"""
    2) Selction Sort
    How it works:
        Repeatedly find the minimum element and place it at the beginning.

    Time Complexity:
        Best / Worst / Average: O(n^2)

    Dry Run:
    Sort [5, 1, 4]

    Pass    Find Min    Swap            Result
    1       Min = 1     Swap with 5     [1, 5, 4]
    2       Min = 4     Swap with 5     [1, 4, 5]
"""

def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

arr = [5, 3, 6, 2, 45, 34, 22, 64, 1]
selection_sort(arr)
print(arr)

"""
    3) Insertion Sort
    How it works:
        Build the sorted array one item at a time by inserting elements into their correct position.

    Time Complexity:
        Best Case: O(n) (already sorted)
        Worst / Average: O(n^2)

    Dry Run:
    Sort [5, 1, 4]
    Step    Insert  Shift       Result
    1       1       Shift S     [1, 5, 4]
    2       4       Shift S     [1, 4, 5]
"""

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

arr = [5, 3, 6, 2, 45, 34, 22, 64, 1]
insertion_sort(arr)
print(arr)

"""
    Sorting Summary Table
    Algorithm       Best Case   Average Case    Worst Case  Stable  In-Place
    Bubble Sort     O(n)        O(n^2)          O(n^2)      Yes     Yes 
    Selection sort  O(n^2)      O(n^2)          O(n^2)      X       Yes
    Insertion Sort  O(n)        O(n^2)          O(n^2)      Yes     Yes
"""

"""
    Hashing
    Hash Function
    A hash function maps keys to indicies in a hash table.
    Index = hash(key) % table_size
"""

# Example in Python (Using Dictionary):
# Python handles hashing internally in dict
hash_table = {}
hash_table["Name"] = "Alice"
hash_table["Age"] = 25

print(hash_table["Name"])   # Alice
# Custom Hashing with Collision (Chaining):

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_func(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        idx = self.hash_func(key)
        self.table[idx].append((key, value))

    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"{i}: {bucket}")

# Example
ht = HashTable(5)
ht.insert("apple", 10)
ht.insert("banana", 20)
ht.insert("grape", 15)
ht.display()