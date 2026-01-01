import matplotlib.pyplot as plt
import numpy as np

# Genrate Random data
data = np.random.normal(loc=70, scale=10, size=1000)

# Create a histogrm
plt.hist(data, bins=20, color="blue", edgecolor='black', alpha=0.7)

# Customize the plot
plt.xlabel("Test Scores")
plt.ylabel("Frequency")
plt.title("Distribution of Student Test Scores")
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Show the plot
plt.show()