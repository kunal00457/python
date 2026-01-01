import pandas as pd
"""
    What is a Series ?
    A Pandas Series is like a colum n in a table.
    It is a one-dimensional array holding data of any type.
"""
a=[1, 7, 2]
myvar = pd.Series(a)
print(myvar)

"""
    Labels
    If nothing else is specified, the values are labeled with their Index number. First value has index 0, second value has index 1 etc.
    This label can be used to access a specified value.
"""
print(myvar[1])

"""
    Create Labels
    With thr index argument, you can name your own labels.
"""

myvar = pd.Series(a, index = ["x", "y", "z"])
print(myvar)
print(myvar["y"])

"""
    Key/Value Objects as Series
    You can also use a key/object, like a dictionary, when creating a Series.
    Note: The keys of the dictonary become the labels.
"""
calories = {"Day1": 420, "Day2": 380, "Day3": 390}
myvar = pd.Series(calories)
print(myvar)

myvar = pd.Series(calories, index = ["Day1", "Day2"])
print(myvar)