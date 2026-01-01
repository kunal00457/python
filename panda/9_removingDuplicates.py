import pandas as pd
"""
    Discovering Duplicates
    Dulicatees rows are rows that have been registered more tha one time.
    By taking a look at our test data set, we can assume that row 11 and 12 are duplicaters.
    to discover duplicates, we can use the duplicated() method.
    the duplicated() method returns a boolean values for each row:
"""
df = pd.read_csv("panda/fitness_data.csv")
print(df.duplicated())

"""
    Removing Duplicates
    To remove duplicates, use the drop_duplicates() method.
"""
df.drop_duplicates(inplace = True)
print(df.to_string())
# Notice that row 12 has been removed from the result.
# Remember: The (Inplace = True) will make sure that the method does NOT returns a new DataFrame, but it will remove all duplicates from the original DataFrame.