import matplotlib.pyplot as plt
import numpy as np

# Sample data
study_hours = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
test_scores = [50, 55, 60, 65, 70, 75, 80, 85, 90, 95]

# Create a line plot
plt.scatter(study_hours, test_scores, color="blue", marker='o', edgecolor='black', s=100, label="students")

# Customize the plot
plt.xlabel("Study Hours")
plt.ylabel("Test Scores")
plt.title("Study Hours Vs Test Scores")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)

# Show the plot
plt.show()