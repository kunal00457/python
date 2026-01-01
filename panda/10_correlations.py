import pandas as pd
"""
    Finding Relationships
    A great aspect of the Pandas module is the correlation() method.
    The corr() methodcalculates the relationship between eaach column in your data set.
    Notes: the corr() method idgnoes "not numeric" columns.
"""
df = pd.read_csv("panda/data.csv")
print(df.corr())

"""
    Result Explained
    The result of the corr() method is a table with a lot of numbers that represents how well the 
    relationship is between two columns.
    The number varies from -1 to 1.

    1 means that there is a 1 to 1 relationship (a perfect correlation), and for all this data set, 
    each time a value went up in the first column, the other one went up as well.

    0.9 is also a good relationship, and if you increase one value, the other will probably increases
    as wll.

    -0.9 would be just as good relationship as 0.9, but if you increases one value, the other will
    probably go down.
    
    0.2 means NOT a good relationship, meaning that if one value goes up does not mean that the other
    will.

    What is good correlation?
    It depends on the use, but I think it is safe to say you have to have at least 0.6 (or -0.6) to call
    it a good correlation.

    Perfect Correlation:
    We can see that "Duration" and "Duration" got the number 1.000000, which makes sense, each column
    always has a perfect relationship with itself.

    Good Correlation:
    "Duration" and "Calories" got a 0.922721 correlation, which is a very good correlatio, and we can
    predict that the longer you work out , the more calories you burn, and the other way around: if you
    burned a lot of calories, you probably had along work out.

    Bad Correlation:
    "Duration" and "Maxpulse" got a 0.009403 correlation, which is a very bad correlation, meaning that 
    we can not prdict that max pulse by just looking at the duration of the work out, and vice versa.

"""