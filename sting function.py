#upper and lower case
"""for upper case"""
a="hello, world!"
print(a.upper())

"""for lower case"""
a="HELLO, WORLD!"
print(a.lower())

#Remove white space
"""
    white space is the space berfore and/or after the actual txt.
    this string metyhod remove whitespace fromg the begining or the end.
"""
a=" Hello, world! "
print(a.strip())

#Replace string
"""
    This replace() method replace a string with another string.
"""
a="Hello ,world!"
print(a.replace("H","J"))

#Split string
"""
    The split() method returns alist where the target betwwen the specified separator becomes the list items.
    The split() method splits the string into substings if it find i nstances of the separator
"""
a="Hello, world!"
print(a.split(","))

#String concatenatiom
"""
    to concatente, or combiine, two strings you can use the + operator.
    Merge variable with the variable 'b' and 'c'.
"""
a="Hello"
b="world!"
c=a+b
print(c)
"""
    to add space between 'a' and 'b'
"""
a="Hello"
b="world!"
c=a+ " " +b
print(c)
"""
    String format
    f-sring: simply put f in front of the string literal, and add curly brackets{} as
    placeholder for variables and other opreations 
"""
age=35
txt=f"my name is john,I am {age}"
print(txt)
"""
    placeholders are modifier to format the value
"""
price=50
txt=f"The price is {price:.2f} dollars"
print(txt)

txt=f"the price is {28*50} dollars"
print(txt)