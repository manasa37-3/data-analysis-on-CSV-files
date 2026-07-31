import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("sales_data.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Shape of DataFrame
print("\nShape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Create Total Sales column
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nData with Total Sales:")
print(df)

# Total sales by category
category_sales = df.groupby("Category")["Total_Sales"].sum()

print("\nSales by Category:")
print(category_sales)

# Total sales by product
product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nSales by Product:")
print(product_sales)

# Filter rows where Quantity > 5
print("\nProducts with Quantity > 5:")
print(df[df["Quantity"] > 5])

# Bar Chart
plt.figure(figsize=(6,4))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Category-wise Sales")
plt.ylabel("")
plt.show()