import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset (keep this file in the same folder as the script)
df = pd.read_csv("sales_dataset.csv")

# 1. Monthly sales trend
monthly_sales = df.groupby("Month", sort=False)["Sales_INR"].sum()
plt.figure(figsize=(9, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (INR)")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.show()

# 2. Sales by category
category_sales = df.groupby("Category")["Sales_INR"].sum().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
plt.bar(category_sales.index, category_sales.values)
plt.title("Total Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales (INR)")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()

# 3. Units sold share
units = df.groupby("Category")["Units_Sold"].sum()
plt.figure(figsize=(7, 5))
plt.pie(units.values, labels=units.index, autopct="%1.1f%%", startangle=90)
plt.title("Share of Units Sold by Category")
plt.tight_layout()
plt.savefig("units_share.png")
plt.show()

# Summary insights
print("Total sales:", df["Sales_INR"].sum())
print("Total units sold:", df["Units_Sold"].sum())
print("\\nSales by category:\\n", category_sales)
print("\\nMonthly sales:\\n", monthly_sales)
