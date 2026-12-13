import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_excel(
    "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Convert sales column
df["Total_Sales"] = pd.to_numeric(
    df["Total_Sales"], errors="coerce"
)

# Remove missing values
df = df.dropna(
    subset=["Customer_ID", "Total_Sales"]
)

# Calculate customer-level metrics
clv = df.groupby("Customer_ID").agg(
    Total_Revenue=("Total_Sales", "sum"),
    Total_Transactions=("Total_Sales", "count"),
    Average_Transaction_Value=("Total_Sales", "mean")
)

# Sort by revenue
clv = clv.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Display top 10 customers
print("\nTOP 10 CUSTOMERS BY REVENUE")
print(clv.head(10))

# Overall statistics
print("\nCUSTOMER VALUE STATISTICS")

print(
    "Average Customer Revenue:",
    clv["Total_Revenue"].mean()
)

print(
    "Highest Customer Revenue:",
    clv["Total_Revenue"].max()
)

print(
    "Total Customers:",
    len(clv)
)

# Export customer value data
clv.to_csv(
    "reports/day5_customer_lifetime_value.csv"
)

# Visualize top 10 customers
plt.figure(figsize=(10, 6))

clv.head(10)["Total_Revenue"].plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Customer ID")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "reports/day5_top_customers_revenue.png"
)

plt.show()

print("\nCustomer value analysis completed!")