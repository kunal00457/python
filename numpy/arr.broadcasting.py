import numpy as np
"""
Numpy Broadcasting
In Mathematical operation, we may need to consider the arrays of different shapes. Numpy can perform such
operation where the array of different shapes are involved.

Consider the following example to to multiply two array. 
"""
a = np.array([1,2,3,4,5,6,7])
b = np.array([2,3,4,6,7,10,12,14])
c = a*b
print(c)

"""
However, in the the above example, if we consider arrays of different shapes,we will get the errors as showm below.
"""

a = np.array([1,2,3,4,5,6,7])
b = np.array([2,4,6,8,10,12,14,19])
c = a*b
print(c) # valueerror: operand could not be broadcast with the shapes(7,) (8,)

"""
In the above example, we can see that the shapes of the two arrays are not similar and therefore they cannot be multiplied together.
"""

a = np.array([[1,2,3,4],[2,4,5,6],[10,20,39,3]])
b = np.array([2,4,6,8])
print("\nprinting array a..")
print(a)
print("\nprinting array b..")
print(b)
print("\nadding array a and b ..")
c = a + b
print(c)