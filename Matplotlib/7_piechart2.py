import matplotlib.pyplot as plt

# Data: Fruit Sales distribution
labels = ["Apple","Banana","Orange","Grapes"]
sizes = [50,80,60,90]
colors = ['red','yellow','orange','purple']
explode = (0.1, 0, 0, 0)

# Create a pie chart
plt.pie(sizes, labels=labels, autopct='%1.1f%%' ,colors=colors, startangle=140, explode=explode, wedgeprops={'edgecolor':'black'})

# Add title
plt.title("Fruit Sales Distribution")

# Add legend
plt.legend(labels, loc="best")

# Show the plot
plt.show()