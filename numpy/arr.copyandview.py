import numpy as np
"""
Numpy Copies and Views
The copy of an input array is physically stored at some other location and the content stored at that particular location is return which is the copy of the largest array whereas the diiferent view of the same memory location is returned in the case of view.

In this section of the tutorial, we will consider the way by which, the differenyt copies and views are generated from some memory location.

Array Assignment
The assignment of a numpy to another array doesn't make the diret copy of the original array, instead, it makes another array with the universak identifier of the array similar to the pointer in C.

Consider the following.
"""

# Example
a = np.array([[1,2,3,4],[9,8,2,3],[1,2,3,19]])
print("Original Array:\n",a)
print("\nID of array a:",id(a))
b = a
print("\nmaking copies of the array a")
print("\nID of b:",id(b))
b.shape = 4,3
print("\nChanges on b also reflect to a:")
print(a)  

"""
ndarray.view() method
The ndarray.view() method returns the new array object which contains the same content as the original array does. Since it is a new array object, changes made on this object do not reflect the original array.

Consider the following.
"""

# Example
a = np.array([[1,2,3,4],[9,8,2,3],[1,2,3,19]])
print("Original Array:\n",a)
print("\nID of array a:",id(a))
b = a.view()
print("\nID of b:",id(b))
print("\nprinting the view b")
print(b)
b.shape = 4,3
print("\nChanges made to view b do not reflect a")
print("Original Array:\n",a)
print("\nview\n",b)

"""
ndarray.copy() function
It returns the deep copy of the original array which doesn't share any memory with the original array.the modification made to the deep copy of the original array doesn't reflect the original array. 
"""

# Example
a = np.array([[1,2,3,4],[9,8,2,3],[1,2,3,19]])
print("Original Array:\n",a)
print("\nID of array a:",id(a))
b = a.view()
print("\nID of b:",id(b))
print("\nprinting the deep copy b")
print(b)
b.shape = 4,3
print("\nChanges made to copy b do not reflect a")
print("Original Array:\n",a)
print("\ncopy\n",b)