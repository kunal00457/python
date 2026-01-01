"""
    Queue
    Queue (List Implementation): Introduction to Queue (FIFO [First In First OUt] ), Operations on Queue (INSERT and DELETE) and its implementaion in Python.
"""
"""
    Queue (FIFO) - First In First Out
    A queue is a linear data structure that follows the FIFO principle:
    The First element inserted is the First One to be removed.
    Think of it like a line at a ticket counter: people are served in the order they arrive.

    Operations on Queue
        INSERT (Enqueue)  Add an element to the rear of the queue.
        DELETE (Dequeue)  Remove an element from thr front of the queue.
"""

# Python Implementation using List
# Queue using List

queue = []

# Enqueue Operation
queue.append('A')
queue.append('B')
queue.append('C')
print("Inital Queue:", queue)

# Dequeue Operation
print("Element removed:", queue.pop(0))
print("Queue after Dequeue:", queue)

# Note: using pop(0) is inefficient for large because it shifts all elements, for better performance, use collection.deque.

"""
    DQueue (Double - Ended Queue)
    A Deque (pronounced "deck") is a queue where you can insert and delete from both ends front and rear.
    Python Implementation using collection.deque
"""
from collections import deque

# Creating a deque
dq = deque()

# Adding elements
dq.append('A')      # Add to rear
dq.appendleft('B')  # Add to front
print("Deque after insertion:", dq)

# Removing elements
dq.pop()
dq.popleft()
print("Deque after deletion:", dq)

"""
    When to Use What?
    Structur    Insertion   Deletion    Use Case
    Queue       Rear        Front       Tasks scheduling, printer queue
    Deque       Booth ends  Both ends   Browser history, palindrome check, sliding window problems.
"""
