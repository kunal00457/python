import numpy
"""
Numpy Ndarray:
Ndarray is the n-dimensional array object defined in the numpy which stores the collection of the similar type of
elements. In other words we can define a ndarray as the collection of the data types (dtype) objects. 
"""
a = numpy.array
print(a)
a = numpy.array([1,2,3])
print(a)
print(type(a))

# To create a multidimensional array objecct , use the following syntax.
a = numpy.array([[1,2,3],[4,5,6]])
print(a)

# To change the data type of array
a = numpy.array([1,3,5,7],complex)
print(a)

"""
Find the dimesion of Array
the ndim function can be used to find the dimensions of array.
"""

arr = numpy.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print(arr.ndim)
print(arr)

# Finding the size of the element
print("Each item conatain",arr.itemsize,"bytes")

# Finding the data types of array item
print("each item is of the type",arr.dtype)

# Finding the shape and size of the array
print("Array Size",arr.size)
print("Shape",arr.shape)

"""
Reshaping the array objects
the reshape() function associated with the ndarray object is used to reshape the array.howevr, the numpy
parameters indicating the row and columns of the new shape of the array.
"""
print("Printing the original array....")
print(arr)
arr = arr.reshape(4,3)
print("Printing the reshape array....")
print(arr)

"""
Slicing in the Array:
silicing in the Numpy array is the way to extract a range of elemnets from an array.Silicing in the array is
performed in the same way as it is performed in the python list.
"""
print(arr[0,1])
print(arr[2,0])
# The above program print the 2nd element from the 0th index and 0th element from the 2nd index of the array

"""
Linspace
The linspace() function removes the evenly spaced values over the given interval
"""
b = numpy.linspace(5,10,15) #prints 10 value which are evenly spaced over the given interval 5-15
print(b)

# Finding the maximum, minimum, and sum of the array element
print("the maximum elemnt:",arr.max())
print("the minimum elemnt:",arr.min())
print("the sum of the elemnt:",arr.sum())

"""
Numpy Array Axis
A Numpy multi-dimensional array is represented by the axis where axis-0 represents the columns and axis-1
represents the rows. We can mention the axis to perform row-level or column-level calculation like the addition
of row or coulms elements
To caluclate the maximum element among each column, the minimum element among each row, and the additio  of all
the row elemnts, consider the following examples:
"""
print("The maximum elements of column:",arr.max(axis = 0))
print("The minimum elements of rows:",arr.min(axis = 1))
print("The sum of all rows:",arr.sum(axis = 1))

"""
Finding square root and standard deviation
The sqrt() and std() function asssociated with numpy array used to find the square root and standard deviation,
Standard deviation means how much each element of the array varies fro the mean valueof the numpy array.
"""
print(numpy.sqrt(arr))
print(numpy.std(arr))

"""
Arthmetic operation on the array
Rhe numpy module allows us to perform the arthmetic operations on multi-dimensional array directly.IN the
following example: 
"""
a1 = numpy.array([[1,2,30],[10,15,4]])
b1 = numpy.array([[1,2,3],[12,19,29]])
print("Sum of array a and b\n",a1+b1)
print("Product of array a and b\n",a1*b1)
print("Division of array a and b\n",a1/b1)

"""
Array Concatenation
The numpy provides us with the vertical stacking and horizontal stacking which allow us to concatenatin to multi-dimensional
"""
print("Array vertically concatenated\n",numpy.vstack((a1,b1)))
print("Array horizontal concatenated\n",numpy.hstack((a1,b1)))
# numpy
# tenserflow
# opencv