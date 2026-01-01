import pandas as pd
"""
    Read CSV Files
    A simple way to store bid data sets is to use CSV files(coma separate files).
    CSV files conatins plain text and is a well know format that can be read by everyone including Pandas.
    In our example we will be using a CSV file called 'data.csv'.
"""
df = pd.read_csv("panda/data.csv")
print(df.to_string()) # Tip: use to_stirng to print thr entire dataframe.
# If you have large DataFrame with many rows, Pandas will only return the first 5 rows, and the last 5 rows:

"""
    Max_rows
    The number of rows  returned is defined in pandas option settings.
    You can check your system's maximum rows with the pd.options.display.max_rows statement
"""
print(pd.options.display.max_rows)

"""
    In my system the number is 60, which means that if the DataFrame contains more than 60 rows, the print(df) statement call will returns only the header and the first and last 5 rows.
    You can change the maximum rows number with the same statement.
"""
pd.options.display.max_rows = 200
df = pd.read_csv('panda/data.csv')
print(df)