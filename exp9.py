import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Date": [
        "2026-01-05", "2026-01-12", "2026-01-18", "2026-01-24",
        "2026-02-03", "2026-02-10", "2026-02-15", "2026-02-22",
        "2026-03-04", "2026-03-11", "2026-03-17", "2026-03-25",
        "2026-04-02", "2026-04-09", "2026-04-16", "2026-04-23",
        "2026-05-03", "2026-05-10", "2026-05-17", "2026-05-24",
        "2026-06-02", "2026-06-09", "2026-06-16", "2026-06-23"
    ],
    "Product": ["Laptop", "Phone", "Chair", "Desk"] * 6,
    "Category": ["Electronics", "Electronics", "Furniture", "Furniture"] * 6,
    "Region": ["North", "South", "East", "West"] * 6,
    "Units_Sold": [
        3, 8, 6, 4, 2, 7, 5, 3, 4, 9, 7, 5,
        3, 6, 8, 4, 5, 10, 6, 7, 4, 8, 9, 5
    ],
    "Unit_Price": [52000, 18000, 3500, 7200] * 6
}

df = pd.DataFrame(data)

df["Date"] = pd.to_datetime(df["Date"])

df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

print("----- RETAIL SALES DATASET -----")
print(df.head())

print("\nTotal Units Sold:", df["Units_Sold"].sum())

print("Total Revenue: Rs.", df["Revenue"].sum())

monthly_sales = df.groupby(
    df["Date"].dt.to_period("M")
)["Revenue"].sum()

print("\n----- MONTHLY REVENUE -----")
print(monthly_sales)

category_sales = df.groupby(
    "Category"
)["Revenue"].sum()

print("\n----- CATEGORY-WISE REVENUE -----")
print(category_sales)

region_sales = df.groupby(
    "Region"
)["Revenue"].sum()

print("\n----- REGION-WISE REVENUE -----")
print(region_sales)

# Line Chart
plt.figure(figsize=(9, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.show()

# Bar Chart
plt.figure(figsize=(8, 5))

category_sales.plot(kind="bar", edgecolor="black")

plt.title("Category-wise Revenue Comparison")
plt.xlabel("Product Category")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()
plt.show()

# Pie Chart
plt.figure(figsize=(7, 7))

plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Region-wise Revenue Distribution")
plt.tight_layout()
plt.show()

# Scatter Plot
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Units_Sold"],
    df["Revenue"],
    marker="o"
)

plt.title("Units Sold vs Revenue")
plt.xlabel("Units Sold")
plt.ylabel("Revenue (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.show()

print("\nData Visualization Completed Successfully!")