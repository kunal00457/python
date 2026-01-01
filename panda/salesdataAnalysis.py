import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step2: Load the sales data(csv)
df = pd.read_csv("panda/sales_data.csv") # load sales data from csv
df.head() # show first five rows

# step 3: Check for Misiing Data
print(df.isnull().sum()) # Check for missing values
df.dropna(inplace = True) # Remove misiing rows

# Step 4: Basic Sales Metrics
total_sales = df["Total Price"].sum()
average_sales = df["Total Price"].mean()
top_product = df.groupby("Product")["Total Price"].sum().idxmax()

print(f"Total Sales: ${total_sales}")
print(f"Average Sales: ${average_sales}")
print(f"Best-Selling Product: {top_product}")

# Step 5: Data Visualization
# Bar chart: Sales per Product
plt.figure(figsize=(10,5))
sns.barplot(x = df["Product"], y = df["Total Price"], estimator = sum)
plt.xticks(rotation=45)
plt.title("Total Sales per Product")
plt.show()

# Sales Trend over Time
df["Date"] = pd.to_datetime(df["Date"]) # Convert to Data Format
df_grouped = df.groupby("Date")["Total Price"].sum()

plt.figure(figsize = (12,6))
plt.plot(df_grouped, marker = 'o')
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.grid(True)
plt.show