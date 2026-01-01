import numpy as np
import numpy.matlib
"""
NumPy Matrix Library
NUmpy  contains a matrix library, i.e. numpy.matlib which is used to configure the matrices instead of ndarray objects.
    numpy.empty() function
This function is used to return a new matrix with the unintialized entries. The syntax to use this function is given below.
    numpy.matlib.empty(shape, dtype, order)

It accepts the following paramter.
shape: It is the tuple defining the shape of the matrix.
dtype: It is the data type of the matrix.
order: It is the insertion order of the matrix, i.e. C or F

Consider the following.
"""

# Example
print(numpy.matlib.empty((3,3),dtype=int))

"""
numpy.matlib.zeros() function
this function is used to create the matrix where entries are intialized to zero.
Consider the Following.
"""

# Example
print(numpy.matlib.zeros((4,3)))

"""
numpy.matlib.zeros() function
This function returns a matix with all the elements intialized to 1.
Consider the following.
"""

# Example
print(numpy.matlib.ones((2,2)))

"""
numpy.matlib.eye() function
This function returns a matix with the diagonal elements intialized to 1 and zero elements. The syntax to  use this function is given below.
    numpy.matlib.eye(n, m, k, dtypes)
It accepts the following parameters.
n: It represents the number of rows in the resulting matrix.
m: It reprents the number of columns, default to n.
k: It is the index of diagonal.
dtype: It is the data type of the output.
Consider the following.
"""

# Example
print(numpy.matlib.eye(n = 3, M = 3, k = 0, dtype = int))

"""
numpy.matlib.identify() function
This function is used to return an identity matix of the given size. An identity matrix is the one with diagonal intialized to 1 and all other elements to zero.
Consider the following.
"""

# Example
print(numpy.matlib.identity(5, dtype = int))

"""
numpy.matlib.rand() function
This function is used to generate a matix where all the entries are intialized with random values.
Consider the following.
"""

# Example
print(numpy.matlib.rand(3, 3))
