import numpy as np
"""
Numpy string sunctions
Numpy conatins the following functions for the operation on the arrays of dtype string
"""

# numpy.char.add() method example
print("Concatenation two string array:")
print(np.char.add(['welcome','Hi'],[' to javapoint',' read python']))

# numpy.char.mulyiply() method example
print("Printing a string multiple times:")
print(np.char.multiply("hello",3))

# numpy.char.center() method example
print("padding the string through left and right with the fill char *")
# numpy.char.center(string, width, fillchar)
print(np.char.center("Javapoint",20,'*'))

# numpy.char.capitalize() method example
print("Capitalizing the string using capitalize()...")
print(np.char.capitalize("welcome to javapoint"))

# numpy.char.title() method example
print("converting the string into title cased version...")
print(np.char.title("welcome to javapoint"))

# numpy.char.lower() method example
print("converting all the charcaters of the string into lower...")
print(np.char.lower("WELCOME TO JAVAPOINT"))

# numpy.char.upper() method example
print("converting all the charcaters of the string into upper...")
print(np.char.upper("welcome to javapoint"))

# numpy.char.split() method example
print("Splitting the String word by word ...")
print(np.char.split("welcome to javapoint"),sep= " ")

# numpy.char.splitlines() method example
print("Splitting the string line by line...")
print(np.char.splitlines("Welcome\nTo\nJavapoint"))

# numpy.char.strip() method example
str = "     welcome to javapoint"
print("Original string:",str)
print("Removing the leading and trailing whitespaces free the string")
print(np.char.strip(str))

# numpy.char.join() method example
print(np.char.join(":","HM"))

# numpy.char.replace() method example
str = "welcome to javapoint"
print("Original string:",str)
print("Modified string: ",end=" ")
print(np.char.replace(str,"welcome to","ww."))

# numpy.char.encode() and decode() method example
enstr = np.char.encode("welcome to javapoint","cp500")
dstr = np.char.decode(enstr, "cp500")
print(enstr)
print(dstr)