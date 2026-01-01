import matplotlib.pyplot as plt

# Sample data
categories = ["Apple","Banana","Orange","Grapes"]
values = [50,80,60,90]

# Create a line plot
plt.bar(categories, values, color=['red','yellow','orange','purple'], edgecolor='black')

# Customize the plot
plt.xlabel("Fruits")
plt.ylabel("Quantity sold")
plt.title("Fruit sales data")
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Show the plot
plt.show()