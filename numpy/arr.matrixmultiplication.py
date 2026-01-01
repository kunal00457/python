import numpy as np
"""
Numpy Multiplication matrix
Multiplication of matrix is an operation which produces a single matix by taking teo matricees as input and multiplying the rows of the column of the secong matrix. THe numbers of rows in the first matirx should be equal to the number of columns in the second matrix.

In Pytonn, the process of multiplying the matices is knoen as vectorization. The main objective of vetorization is to reduce the loops which are using explicitly.

there are three methods which can perform numpy using matix multiplication

First is the use of multiply() function, which performs element wise mulyiplication of the matrix.
First is the use of mutual() function, which performs the matrix product of two arrays.
First is the use of the dot() function, which performs dot product of the two arrays.
"""

# Example 1: Element-wise matrix multiplication
arr1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
arr2 = np.array([[9,8,7],[6,5,4],[3,2,1]])
result = np.multiply(arr1, arr2)
print(result)

# Example 1: Matrix product
arr1 = np.array([[1,2,3],[4,5,6],[7,8,9]],ndmin = 3)
arr2 = np.array([[9,8,7],[6,5,4],[3,2,1]],ndmin = 3)
result = np.multiply(arr1, arr2)
print(result)