import matplotlib.pyplot as plt

# Sample data
x = [1,2,3,4,5]
y = [10,50,25,30,50]

# Create a line plot
plt.plot(x, y, marker='o', linestyle='--', color='b', linewidth=2, markersize=8, label="Sales trend")

# Customize the plot
plt.xlabel("Days")
plt.ylabel("Sales")
plt.title("Sales Over Time")
plt.legend()
plt.grid(True)

# Show the plot
plt.show()