import os
import pandas as pd
import matplotlib.pyplot as plt

print("Current directory:", os.getcwd())

data_path = "data/sales.csv"

if os.path.exists(data_path):
    print('found the file')
else:
    print(f'unable to find the folder at this directory {data_path}')


# Create a dataframe
df = pd.read_csv(data_path)
#  calculate revenue
df["revenue"] = df["quantity"] * df["price"] #inserted new column that sho

print(df)
# Group revenue by product
sales = df.groupby("product")["revenue"].sum()

print(sales)

# create the chart
plt.figure(figsize=(10, 6),facecolor='pink',edgecolor='red')
plt.bar(sales.index, sales.values)

plt.xlabel("Products")
plt.ylabel("Revenue ($)")
plt.title("Product-wise Sales Revenue - 2024")

plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('sales_chart.png')
plt.show()



