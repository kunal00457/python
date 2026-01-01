import numpy
"""
numpy.empty
as the name specifies, the empty routine is used to create an uniniyisalized array of specified shape and data type
numpy.empty(shape, dtype = float, order = 'C')
it accepts the foolowing paramters

shape: The desired shape os specified array.
dtype: The data type of the array items. The default in the float.
order: The deafult order id=s the c-style row major order. It can be set to F for Fortan-style column-major order.
"""

arr = numpy.empty((3,2), dtype = int)
print(arr)

"""
numpy.zero
This routine is used to create the numpy array with the specified shapw where each numpy item is initialize to 0
numpy.zero(shape, dtype = float, order = 'C')
it accepts the foolowing paramters

shape: The desired shape os specified array.
dtype: The data type of the array items. The default in the float.
order: The deafult order id=s the c-style row major order. It can be set to F for Fortan-style column-major order.
"""

arr = numpy.zeros((3,2), dtype = int)
print(arr)

"""
numpy.ones
This routine is used to create the numpy array with the specified shapw where each numpy item is initialize to 1.
numpy.ones(shape, dtype = float, order = 'C')
it accepts the foolowing paramters

shape: The desired shape os specified array.
dtype: The data type of the array items. The default in the float.
order: The deafult order id=s the c-style row major order. It can be set to F for Fortan-style column-major order.
"""

arr = numpy.ones((3,2), dtype = int)
print(arr)