import matplotlib.pyplot as plt
import numpy as np

# Sample data
categories = ["Apple","Banana","Orange","Grapes"]
sales_jan = [50,80,60,90]
sales_feb = [70,60,85,100]

# X-axis position
x = np.arange(len(categories))
width = 0.4

# Create the bar chart foe two datasets
plt.bar(x - width/2, sales_jan, color="blue", label="January Sales")
plt.bar(x + width/2, sales_feb, color="green", label="February Sales")

# Add value label on top each other
for i in range(len(categories)):
    plt.text(x[i] - width/2, sales_jan[i] + 2, str(sales_jan[i]), ha='center', fontsize=10, fontweight='bold', color='black')
    plt.text(x[i] + width/2, sales_feb[i] + 2, str(sales_feb[i]), ha='center', fontsize=10, fontweight='bold', color='black')

# Customize the plot
plt.xlabel("Fruits")
plt.ylabel("Quantity sold")
plt.title("Fruit Sales Comarison (Jan Vs Feb)")
plt.xticks(x, categories)
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Show the plot
plt.show()