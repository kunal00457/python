import pandas as pd
"""
    Viewing the Data
    One pf the most used method for getting a quick overreview of the DataFrame, is the head() method.
    The head() Method retuen the headers and a specified numbe rof rows, starting from the top.
    Note : if the number of rows is not specified , the head() method will return the 5 rows.
"""
df = pd.read_csv("panda/data.csv")
print(df.head(10))
print(df.head())

"""
    There is also a tail() method for viewing the last rows of the DataFrame.
    The tail() method returns the header and a specified number of rows, starting from the bottom.
"""
print(df.tail(10))
print(df.tail())

"""
    Info about the Data
    The DataFrame object has a method called info(), that gives you more information about the data set.
"""
print(df.info())

"""
    Null Values
    The info() method also tells us how many Non-Null values there are present ineach column, and in our data set it seems like there are 164 of 169 Non-Nul values in the "Calories" column.
    Which means that there are 5 rows with no value at all, and you should consider removing rows with empty values. This is a step towards what is called cleaning data.  
"""