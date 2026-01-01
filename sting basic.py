# srting
print("It is alright")

# highlight
print("He is called 'johnny'")
print('He is called "johnny"')

# variable
a="hello"
print(a)

#Multipleline string
a="""wedaff weqrrqwr ewrf dff
afdas fadsf gae
geaeds grdfsf hgghe fsd afs
ewarfaefw faa"""
print(a) 

#line break intercept as a code.
#index
a="hello, world!"
print(a[1])
print(a[9])

#loop
"""looping bthrough strings
    slice strings are array,we can loop through the characters,with for loop"""
for x in "banana":
    print(x)

#string lenght
a="Hello, World!"
print(len(a))

#check string
txt="This string is free"
print("free" in txt)
txt="This string is free"
print("expensive" not in txt)
"""condtional check string"""
txt="This string is free"
if "free" in txt:
    print("Yes,'free' is present")
txt="This string is "  
if "free" not in txt:
    print("No, 'free' is not present")

#slicing strings
"""
    you can return a range of character by slicing system
    specify the start index and end index, separated by a colon, to part of string.
"""
b="Hello, World!"
print(b[2:9])
"""
    if starting index is no mention
"""
print(b[:7])
"""
    if ending index is no mention

"""
print(b[4:])
"""
    the negative index starts from the ending side of the string,
    means the the ending index becomes the (-1) index.
"""
print(b[4:-1])
"""
    if both index are negartive than it starts from the ending character of the sring
"""
print(b[-9:-3])