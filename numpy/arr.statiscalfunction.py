import numpy as np
"""
Numpy Statistical function
Numpy providee various statistical function which are used to perform some statistical data analyst.
In this section of the tutorial, we will discuss the statistical function provided by numpy.

Finding the minimum and maximum elements of array/
the numpy.amin() and array.amax() function are used to find the minimum and maximum of the array elements along the specified axis respectively.

Consider the following
"""
# Example
a = np.array([[2,10,20],[80,43,31],[22,43,10]])
print("The original array:\n")
print(a)

print("The minimum elements among the array:",np.amin(a))
print("The maximum elements among the array:",np.amax(a))

print("The minimum elements among the rows of array:",np.amin(a,0))
print("The maximum elements among the rows of array:",np.amax(a,0))

print("The minimum elements among the coloums of array:",np.amin(a,1))
print("The maximum elements among the columns of array:",np.amax(a,1))

"""
Numpy.ptp() function
The name of the function numpy.ptp() is derived from the name peak-to-peak. It is used to reform the range of the values along axis.

Consider the following.
"""
# Example
a = np.array([[2,10,20],[80,43,31],[22,43,10]])

print("Original array:\n",a)

print("\nptp value along axis 1:",np.ptp(a,1))

print("ptp value along axis 0:",np.ptp(a,0))

"""
Numpy.percentile() function
The syntax to use the function is given below:
            numpy.percentile(input, q, axis)
It accepts the following parameter.
Input: It is the input array.
q: It is the perecentile (1-100) which is calculated of the array element.
axis: it is the axis along which the percentile is to be calculated.
Consider the following.
"""

# Example
a = np.array([[2,10,20],[80,43,31],[22,43,10]])
print("array:\n",a)
print("\nPercentile along axis 0",np.percentile(a, 10, 0))
print("Percentile along axis 1",np.percentile(a, 10, 1))

"""
Calculating the median, mean, and average of the array items.
The numoy.median() function:
Median is defined as the value that is used to separate the higher range of the data sample with a lower range of data sample. The function numpy.median is used to calculate the median of the multi-dimensional or one-dimensional arrays.

The numoy.mean() function:
The mean can be calculated by adding all the items of the array dividing the number of array elements.
We can also mention the axis along which the mean can be calculated.

The numoy.average() function:
The numoy.average() function is used to find the weighted average along the axis of the multi-dimensional array where their weights are given in another array.

Consider the following.
"""

# Example
a = np.array([[1,2,3],[4,5,6],[7,8,9]])
print("array:\n",a)
print("\nMedian of array along the axiis 0:",np.median(a,0))
print("Mean of array along the axiis 0:",np.mean(a,0))
print("Average of array along the axiis 1:",np.average(a,1))
