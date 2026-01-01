import  numpy as np
"""
Numpy Bitwise Operators
Numpy provides the following bitwise operators.

1) bitwise_and
    It is used to calculate the bitwise and operation between the corresponding array elements.
2) bitwise_or
    It is used to calculate the bitwise r operation between the corresponding array elements.
3) bitwise_not
    It is used to calculate the bitwise not operation between the corresponding array elements.
4) left_shift 
    It is used to shifts bit representation of the elements to the left.
5) right_shift
    It is used to shifts bit representation of the elements to the right.

bitwise_and Operation:
The numpy provides the bitwise _and() function whivh is used to calculate the bitwise_and operator of  the two operands.
The bitwise and operation is performed on the corresponding bits of the binary representations of the operands. If both the corresponding bit in the operands i set to 1, then only the resultant bit in the AND result will be set to 1 to otherwise it will be set to 0.    
"""

a = 10
b = 12
print("binary represntation of a:",bin(a))
print("binary represntation of b:",bin(b))
print("bitwise_and of a and b:",np.bitwise_and(a,b))

"""
AND Truth Table
The outpost of the AND result of the two bits is 1 if only if boths are 1 otherwise it will be 0
    A   B   AND(A, B)
    0   0   0
    0   1   0
    1   0   0
    1   1   1

bitwise_and Operation:
The numpy provides the bitwise _and() function whivh is used to calculate the bitwise_or operator of  the two operands.
The bitwise and operation is performed on the corresponding bits of the binary representations of the operands. If both the corresponding bit in the operands i set to 1, then only the resultant bit in the OR result will be set to 1 to otherwise it will be set to 0
"""

a = 50
b = 90
print("binary represntation of a:",bin(a))
print("binary represntation of b:",bin(b))
print("bitwise_and of a or b:",np.bitwise_or(a,b))

"""
OR Truth Table
The outpost of the or result of the two bits is 1 if only one of the bits are 1 otherwise it will be 0
    A   B   AND(A, B)
    0   0   0
    0   1   1
    1   0   1
    1   1   1

Invert operation
It is used to calculate the bitwise not the opration of the given operamd.
The 2's complememt is returned if the signed integer is passed in the function.  
"""

arr = np.array([20],dtype=np.uint8)
print("Binary represenatation:",np.binary_repr(28,8))
print(np.invert(arr))
print("Binary represenatation:",np.binary_repr(235,8))

"""
left_shift
It shifts the bits in the binary represenation of the operand to the left by the specified postion.An equal number of 0s are appended from the right.Consider the following example.
"""
print("left shift of 20 by 3 bits",np.left_shift(20,3))
print("Binary representatin of 20 in 8 bits",np.binary_repr(20,8))
print("Binary representatin of 160 in 8 bits",np.binary_repr(160,8))

"""
right_shift
It shifts the bits in the binary represenation of the operand to the right by the specified postion.An equal number of 0s are appended from the left.Consider the following example.
"""

print("right shift of 20 by 3 bits",np.right_shift(20,3))
print("Binary representatin of 20 in 8 bits",np.binary_repr(20,8))
print("Binary representatin of 160 in 8 bits",np.binary_repr(160,8))