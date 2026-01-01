import numpy as np
"""
Numpy Mathematical Functions 
Numpy contains large number of mathematical function which can be used to perform various mathematical operations
    the mathematical functions include trignometric functions, arthmetic functions, and functions for handling complex numbers. Let's discuss yhe mathematical functions.

Trignometric functins
Numpy contains the trignometric functions which are used to to calculate the sine,cosine,and tangent of the differnet angles in radian.
"""

# Example
arr = np.array([0,30,90,120,150,180])
print("\nThe sin value of the angles",end=" ")
print(np.sin(arr * np.pi/180))
print("\nThe cos value of the angles",end=" ")
print(np.cos(arr * np.pi/180))
print("\nThe tangent value of the angles",end=" ")
print(np.tan(arr * np.pi/180))

"""
The numpy.degrees() function can be used to verify the result of these trignometric functions. Consider the following .
"""

# Example
arr = np.array([0,30,60,90])
print("Printing the sin values of different angles")

sinval = np.sin(arr*np.pi/180)
print(sinval)
print("Printing the inverse of the sin")
cosec = np.arcsin(sinval)
print(cosec)
print("Printing the values in degree")
print(np.degrees(cosec))

print("------------------------------------------------------")
print("Printing the cos values of different angles")
cosval = np.cos(arr*np.pi/180)
print(cosval)
print("Printing the inverse of the cos")
sec = np.arccos(cosval)
print(sec)
print("Printing the values in degree")
print(np.degrees(sec))

print("------------------------------------------------------")
print("Printing the tan values of different angles")
tanval = np.tan(arr*np.pi/180)
print(tanval)
print("Printing the inverse of the tan")
cot = np.arctan(tanval)
print(cot)
print("Printing the values in degree")
print(np.degrees(cot))

"""
Rounding Function:
The numpy provides various function that can be used to truncate the value of a decimal float number rounded to a particular precision of decimal numbers. Let' discuss the rounding functions,The numpy rounded to a particulat precison of decimal numbers.
        The numpy.around() function
    This function returns a decimal value rounded to desired position of the decimal, The suntax of the following is given below

            numpy.around(num, decimal)
        
        SN  Paramter    Description
        1   num         It is the input number.
        2   decimal     It is the number of decimals which to which the number is to be rounded.
                        The default value is 0.
                        If this value is negative, then the decimal will be moved to left.
"""

arr = np.array([12.202, 90.23120, 123.020, 23.202])
print("Printing the original array values: ", end= " ")
print(arr)
print("Array values rounded off to 2 decimal position",np.around(arr,2))
print("Array values rounded off to -1 decimal position",np.around(arr,-1))

"""
The numpy.floor() function
This function is used to return the floor value of the input data which is the largest integer not greater than the input value . Consider the following .
"""

# Example
arr = np.array([12.202, 90.23120, 123.020, 23.202])
print(np.floor(arr))
# Output: [12. 90. 123. 23.]

"""
The numpy.ceil() function
This function is used to return the celling value of the array values which is the smallest integer value greater than the arraay element, Consider the following .
"""

# Example
arr = np.array([12.202, 90.23120, 123.020, 23.202])
print(np.ceil(arr))
# OUtput: [13.  91.  124.  24.]