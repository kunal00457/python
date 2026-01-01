import numpy as np
"""
Numpy Sorting and Searching
Numpy provides a variety of function for sorting and searching. There are various sorting algorithim like quicksort, merge sort, and heapsort which is implemented using thenumpy.sort() function. The kind of the sorting algorithim to be used in the sort operation must be mentioned in the function call. Let's discuss the sorting alogorithm which is implemented in numpy.sort()

Sn  Algorithm   Worst Case Complexity
1   Quick sort  O (n ^ 2)
2   Merge sort  O (n * log(n))
3   Heap sort   O (n * log(n))

The syntax to use the numpy.sort() function is given below.
    numpy.sort(a. axis, kind, order)
It accepts the following parameters.

1  Input
    It represent the input array which is to be sorted.
2  Axis 
    It represent the axis along which the array is to be sorted. If the axis is not mentioned, then the sorting is done along the last available axis,
3  Kind
    It represent the type of sorting algorithm which is to be used while sorting. If the default is qucik sort.
4  Order
    It represent the filed according to which the array is to be sorted in the case,IF the array conatins the fields.
Consider the following Example.
"""

a = np.array([[1,2,3],[4,5,6],[7,8,9]])
print("Sorting along the columns:")
print(np.sort(a))
print("Sorting along the rows:")
print(np.sort(a, 0))
data_type = np.dtype([('name','S10'),('marks',int)])
arr = np.array([('Mukesh',200),('John',251)],dtype = data_type)
print("Sorting data ordered by name")
print(np.sort(arr,order = 'name'))

"""
numpy.argsort() function
This function is used to performs an indirect sort on an input array that is, it returns an array of indicies of data which is used to convert the array of sorted data.

Consider the following Example.
"""

a = np.array([90, 29, 89, 12])
print("Original array:\n",a)
sort_ind = np.argsort(a)
print("Printing indices of sorted data\n",sort_ind)
sort_a = a[sort_ind]
print("Printing sorted array")
for i in sort_ind:
    print(a[i],end = " ")


"""
Numpy.lexsort function()
This function is used to sort the array using the sequence of indentity. This function perform similarly to the numpy.argsort() which returns the array of indices of sorted data.

Consider the following Example.
"""

a = np.array(['a','b','c','d','e'])
b = np.array([12, 90, 380, 12, 211])
ind = np.lexsort((a, b))
print("Printing indices of sorted data")
print(ind)
print("using the indices to sort the array")
for i in ind:
    print(a[i], b[i])

"""
numpy.nonzero() function
This function is used to find the location of the non-zero elements from the array.
Consider the following Example.
"""

b = np.array([12, 90, 380, 12, 211])
print("Printing the original array",b)
print("Printing location of the non-zero elements")
print(b.nonzero())

"""
numpy.where() function
This function is used to retrurn the indices of all the elements which satisfies a particular condition.
Consider the following Example.
"""

b = np.array([12, 90, 380, 12, 211])
print(np.where(b > 12))
c = np.array([[20, 24],[21, 23]])
print(np.where(c > 20))