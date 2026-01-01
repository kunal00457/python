"""
    Understanding Data
    Data and its puprose,, collection and orgaization; understanding data using statistical method:
    mean, median, standard deviation, variance, data interperation.
"""
"""
    What is Data?
    Data is a collection of facts, figures, or information, often in the form of numbers, text, or observartions.
        Example: Height of students, sales figures. survey responses,

    Purpose of Data
    To make informed decisions.
    To identify trends or patterns.
    To support research, analysis. and predictions.

        Data Collection & Organization
    How Data is Collecteed:
        Syrveys & Questionnaries
        Observation
        Experiments
        Online forms or sensors

    Organization Techniques:
    Tables
    Lists or arrays
    Spreadsheets
    Databases
    CSV/Excel files

    Understanding Data Using Statistics
    1) Mean (Average)
    Sum of all values divided bu number of values.
    Helps understand the central tendency.
""" 

data = [10, 20, 30, 40, 50]
mean = sum(data) / len(data)
print("Mean", mean)  # 30.0
# Interpertation: On average, the values are centered around 30.

# 2) Median: Middle value in a sorted dataset.
import matplotlib.pyplot as plt

plt.hist(data, bins = 5, edgecolor = 'black')
plt.title("Histogram")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.show()