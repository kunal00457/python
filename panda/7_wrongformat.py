import pandas as pd
"""
    Data of Wrong Format
    Cells with Data of Wrong Format can make it difficult, or even impoosible to analyze data.
    To fix it, rou have no two options: remove the rows, or convert all cells in the column into the same format.

    Convert Into a Correct Format
    In our Data Frame, we have two cells with the wrong format, Check out row 22 and 26, the 'Date' column should be string that represents a date:

    Lwts's try to convert all cells in the 'Date; column into dates.
    Pandas has a to_datatime() method for this:
"""
df = pd.read_csv("panda/fitness_data.csv")
df["Date"] = pd.to_datetime(df["Date"])
print(df.to_string())

# As you can see from the result, the date in row 26 was fixed, but the empty date in row 22 got a NaT (Not a Time)
# Value, in other words an empty value. One way to deal with empty valuesis simply removing the entire row.

"""
    Removing Rows
    The result from the converting in the example above us a NaT (Not a Time) value, which can be handled as a NULL value, and we can remove the row by using the dropna() method,
    Remove rows with a NULL value in the "Date"
"""
df["Date"] = pd.to_datetime(df["Date"])
df.dropna(subset = ["Date"], inplace = True)
print(df.to_string())