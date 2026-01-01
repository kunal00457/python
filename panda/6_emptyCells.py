import pandas as pd
"""
    Empty Cells
    Empty Cells can potentially give you a wrong result when you analyze dta.

    Remove Rows
    One way to deal with empty cells is to remove rows that contain empty cells.

    This is usually OK, since data sets can be very big, and removing a few rows will not have a big impact on the result.
    Note: By default, the dropna() nethods returns a new DataFrame, and will not change the original.
"""
df = pd.read_csv('panda/data.csv')
new_df = df.dropna()
print(new_df.to_string())
# Norice in the result that some rows have been removed (row 17, and 91).
# These rows had cells with empty values.

"""
    If you want to change the original DataFrame, use the inplace = True argument:
    Example: Remove all rows with Null Values:
    Note: Now, the Deopna(inplace = True) will NOT return a new DataFrame, but it will remove all rows
    conatining NULL values from the original DataFrame. 
"""
df.dropna(inplace = True)
print(df.to_string())

"""
    Replace Empty Values
    Another way of dealing with empty cells is to insert a new value instead.
    This way you do not have to delete entire rows just because of some empty cells.
    The fillna() method allows us to replace empty cells with a value.
"""
df.fillna(130, inplace = True)
print(df.to_string())
# Notice in the result: Empty cells got the value 130(in row 17 and 91)

"""
    Replace Only for Specified columns
    The example above replaces all empty cells in the whole Data Frame.
    To only replace empty values for one column, specify the column name for the Data Frame:
"""
df["Calories"].fillna(130, inplace = True)
print(df.to_string())
# This operation inserts 130 in empty cells in the "Calories" column (row 17 and 91)

"""
    Replace using Mean, Median or Mode
    A common way to replace the empty cells, is to calculate the mean , median or mode value of the column.
    Pandas uses the mean(), median(), and mode() methods to calculate the respectives values for a specified column.
"""