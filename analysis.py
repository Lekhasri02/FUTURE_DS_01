import pandas as pd

df = pd.read_csv("superstore.csv")

print("Dataset loaded successfully!")
print("Number of rows and columns:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())
print("\nTotal records:", len(df))
print("\nDataset information:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())
print("\nDuplicate rows preview:")
print(df[df.duplicated()].head())

df = df.drop_duplicates()

print("\nAfter removing duplicates:")
print("Remaining records:", len(df))
print("Duplicates remaining:", df.duplicated().sum())

print("\n--- SALES SUMMARY ---")

print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Quantity:", df["Quantity"].sum())
print("Average Sales:", df["Sales"].mean())
print("Average Profit:", df["Profit"].mean())

print("\n--- SALES BY CATEGORY ---")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

print("\n--- SALES BY REGION ---")
print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))

print("\n--- TOP 10 SELLING PRODUCTS ---")

top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

print(top_products)

import matplotlib.pyplot as plt

# Category Sales Chart
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("region_sales.png")
plt.show()

top_products = df.groupby("Product Name")["Sales"].sum().nlargest(10)

plt.figure(figsize=(10, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Selling Products")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

profit_category = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8, 5))
profit_category.plot(kind="bar")
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("profit_by_category.png")
plt.show()

profit_region = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(8, 5))
profit_region.plot(kind="bar")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("profit_by_region.png")
plt.show()

print("\n--- PROFIT BY CATEGORY ---")
print(df.groupby("Category")["Profit"].sum().sort_values(ascending=False))

print("\n--- PROFIT BY REGION ---")
print(df.groupby("Region")["Profit"].sum().sort_values(ascending=False))

print("\n--- PROFIT MARGIN BY CATEGORY ---")

category_summary = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
})

category_summary["Profit Margin (%)"] = (
    category_summary["Profit"] / category_summary["Sales"]
) * 100

print(category_summary)

df.to_csv("cleaned_superstore.csv", index=False)

print("\nCleaned dataset saved successfully!")