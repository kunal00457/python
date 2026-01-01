import pandas as pd
"""
    Worng Data
    "Wrong Data" does not have to be "empty cells" or "wrong format", it can just be wrong,
    like if someone registered "199" instead of "1.99".

    Sometimes you can spot wrong data by looking at the data set, because you have an expectation of what it should be.


    if you take a look at our data set, you can see that in row 7, the duration is 450, but for all the other rows the duration is between 30 and 60.

    It doesn't have to be wrong, but taking in consideration that this is the data set of someone's workout sessions, we conclude with the fact that this person did not work out in 450 minutes. 
"""
"""
    Replacing values
    One way to fix weong values is to replace thwm with something else.
    In our example, it is most likely a typo, and the value should be "45" instead of "450", and we could just insert "45" in row 7:
"""
df = pd.read_csv("panda/fitness_data.csv")
# Example: Set "duration" = 45 in row 7
df.loc[7, "Duration"] = 234
print(df.to_string())

"""
    For small data sets you might be able to replace the wrong data one by one, but not for nig data sets.
    To replace wrong data for larger data sets you can create some rules, e.g. set some boundaries for legal values, and replace any values that are outside of the boundaries.
"""
# Example: loop through all values in the "Duration" column.
# If the value is higher than 120, set it to 120: 
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.loc[x, "Duration"] = 120
print(df.to_string())


"""
    Removing Rows
    Another way of handling wrong data is to remove the rows that contains wrog data.
    This way you do not have to find out what to replace them with, and there is good chance you do not need them to do your analysis.
"""
df = pd.read_csv("panda/fitness_data.csv")
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.drop(x, inplace = True)
# Remember to include the "inplace = True" argument to make the changes in the original DataFrame object instead of returning a copy
print(df.to_string())
