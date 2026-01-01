import sys
# import  matplotlib
# matplotlib.use('Agg')

import pandas as pd
import matplotlib.pyplot as plt
"""
    Plotting :
    Pandas uses the plot() method to create diagram.
    We can use Pyplot, a submodule of the matplotlib library to visualize the diagram on the screen.
""" 

# Example: Import Pyplot from Matplotlib and visualix=ze our DataFrame
# Three lines to make  our complier able to draw:
df = pd.read_csv("panda/data.csv")
# df.plot()
# df.show()
# Two lines to make our complier able to draw:
# plt.savefig(sys.stdout.buffer)
# sys.stdout.flush()

"""
    Scatter Plot:
    Specify that you wnat a sactter plot with the kind argument:
    kind = "scatter"
    A sactter plot needs an x-axis and a y-axis.
    In the Example below we will use "Duration" for the x-axis and "calories" for the y-axis.
    Include the x and y arguments like this:
    x = "Duration", y = "calories"
"""

# df.plot(kind = "scatter", x = "Duration", y = "calories")
# plt.show()
"""
    Remember: In the previous example, we learned that the correlatio between "Duration" and "Calories"
    was 0.922721, and we concluded with the fact that higher duration makes more calories burned,
    By looking at the scatterplot, I will agree.

    Let's create another scatterplot, where there is a bad relationship between the columns, like 
    "duration" and "Maxpulse", with the correlation 0.009403.
"""

# Example: A sactterplot where there are no relationship between the columns:
# df.plot(kind = 'scatter', x = 'duration', y = 'Maxpulse')
# plt.show()
"""
    Histogram:
    Use the kind of argument to specify that yo wnat a histogram:
    kind = 'hist'
    A histogram needs only one column.
    A histogram shoes us the frequency of each interval, e.g. how many workouts lasted between 50 and
    60 minutes?
    In the example below will use the "duration" column to create the histogram:
"""

df["Duration"].plot(kind = 'hist')
plt.show()
# Note: The histogram tells us that there were over 100 workoutsthat lasted between 50 and 60 minutes.