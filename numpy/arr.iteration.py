import numpy as np
"""
Array iteration
Numoy provides an iterator object, i.e., nditer which can be used to iterate over the given array using python standard Iterator interface.
Consider the following example.
"""
a = np.array([[1,2,3,4],[2,4,5,6],[10,20,39,3]])
print("Printing array: ")
print(a)
print("Iterating over the array: ")
for x in np.nditer(a):
    print(x,end=' ')

a = np.array([[1,2,3,4],[2,4,5,6],[10,20,39,3]])
print("Printing array: ")
print(a)
print("Printing the Transpose of the array: ")
at = a.T
print(at)

# This will be san=me as pervious
for x in np.nditer(a):
    print(x,end=' ')

"""
Order of iteration
As we know , there are two ways of storing values into the numpy array:
    F-style order(F-order)
    C-style order(row-major)
Lets see an example of how numpy Iterator Treats the specific orders (F or C)
"""

a = np.array([[1,2,3,4],[2,4,5,6],[10,20,39,3]])
print("Printing array: ")
print(a)
print("Printing the Transpose of the array: ")
at = a.T
print(at)

print("\nIteratin over Transpose array\n")
for x in np.nditer(a):
    print(x,end=' ')
print("\nSorting the transpose array in C-style:\n")
c = at.copy(order = 'C')
print(c)

print("\nIteratin over C-style array:\n")
for x in np.nditer(a):
    print(x,end=' ')

d = at.copy(order = 'F')
print(d)
print("\nIteratin over F-style array:\n")
for x in np.nditer(d):
    print(x,end=' ')

"""
Array values Modification
we cannot modify the array elements during the iteration since the op-flag associated with the Iterator object is set to readonly
"""

a = np.array([[1,2,3,4],[2,4,5,6],[10,20,39,3]])
print("Printing the original array: ")
print(a)
print("\nIteratin over the modified array\n")
for x in np.nditer(a, op_flags = ['readwrite']):
    x[...] = 3 * x
    print(x,end=' ')