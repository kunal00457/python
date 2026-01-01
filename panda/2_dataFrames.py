import pandas as pd
"""
    What is a DataFrame?
    A Pandas DataFrame is a 2 dimensional data structure, like a 2 dimesional array, or a table
    with rows and columns.
"""
data ={
    "calories": [420, 380, 390],
    "duration": [50, 40, 45]
}
# # load data into a DataFrame object:
df = pd.DataFrame(data)
print(df)

"""
    Locate Row
    As you can see from the result above, the DataFrame is like a table with rows and columns.
    Pandas are the loc attribute to return one or more specified row(s)
    Note: This example returns Pandas Series. 
"""
print(df.loc[0])
# use a list of indexs:
print(df.loc[[0,1]]) # Note: when using [], the result is a Pandas DataFrame.

"""
    Named Indexes
    With the index argument, you can name your own indexs.
"""
df = pd.DataFrame(data, index = ["Days1", "Days2", "Days3"])
print(df)

"""
    Locate Named Indexs
    Use the named index in the loc attribute to return the specified row(s).
"""
# refer to the name index:
print(df.loc["Days2"])

"""
    Load file into a DataFrame
    If your data sets are stored in a file , Pandas can load them into a DataFrame
"""
df = pd.read_csv("panda/data.csv")
print(df)