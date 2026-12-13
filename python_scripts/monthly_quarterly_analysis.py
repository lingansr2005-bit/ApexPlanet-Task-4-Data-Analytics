import pandas as pd
import matplotlib.pyplot as plt
# Load cleaned dataset
df = pd.read_excel(
    "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)
# Identify date column
possible_dates = [
    "Order_Date",
    "Order Date",
    "Date",
    "OrderDate"
]
date_column = next(
    (col for col in possible_dates if col in df.columns),
    None
)
if date_column is None:
    raise ValueError("Date column not found. Check dataset columns.")
# Convert date column
df[date_column] = pd.to_datetime(df[date_column], errors="coerce")
# Remove invalid dates
df = df.dropna(subset=[date_column])
# Convert sales column
df["Total_Sales"] = pd.to_numeric(df["Total_Sales"], errors="coerce")
df = df.dropna(subset=["Total_Sales"])
# Create month and quarter columns
df["Month"] = df[date_column].dt.to_period("M")
df["Quarter"] = df[date_column].dt.to_period("Q")
# Monthly revenue
monthly_sales = df.groupby("Month")["Total_Sales"].sum()
# Quarterly revenue
quarterly_sales = df.groupby("Quarter")["Total_Sales"].sum()
# Display results
print("\nMONTHLY SALES")
print(monthly_sales)
print("\nQUARTERLY SALES")
print(quarterly_sales)
# Export results
monthly_sales.to_csv("reports/day4_monthly_sales.csv")
quarterly_sales.to_csv("reports/day4_quarterly_sales.csv")
# Monthly chart
plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/day4_monthly_sales_trend.png")
plt.show()
# Quarterly chart
plt.figure(figsize=(10, 5))
quarterly_sales.plot(kind="bar")
plt.title("Quarterly Revenue Analysis")
plt.xlabel("Quarter")
plt.ylabel("Revenue")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("reports/day4_quarterly_sales.png")
plt.show()
print("\nMonthly and quarterly analysis completed!")