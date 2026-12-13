import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel(
    "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Convert columns
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

df["Total_Sales"] = pd.to_numeric(
    df["Total_Sales"], errors="coerce"
)

# Remove missing values
df = df.dropna(
    subset=["Order_Date", "Total_Sales"]
)

# Extract month
df["Month"] = df["Order_Date"].dt.to_period("M")

# Calculate monthly revenue
monthly_sales = (
    df.groupby("Month")["Total_Sales"]
    .sum()
)

# Calculate monthly growth
monthly_growth = monthly_sales.pct_change() * 100

# Create dashboard figure
fig, axes = plt.subplots(
    2, 1,
    figsize=(14, 10)
)

# Chart 1: Monthly revenue
axes[0].plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

axes[0].set_title("Monthly Revenue Trend")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Revenue")
axes[0].tick_params(axis="x", rotation=45)
axes[0].grid(True)

# Chart 2: Monthly growth
axes[1].bar(
    monthly_growth.index.astype(str),
    monthly_growth.values
)

axes[1].set_title("Month-over-Month Growth")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Growth (%)")
axes[1].tick_params(axis="x", rotation=45)
axes[1].axhline(y=0, linestyle="--")
axes[1].grid(True)

plt.tight_layout()

# Save dashboard
plt.savefig(
    "reports/day4_sales_trend_dashboard.png",
    dpi=300
)

plt.show()

print("Sales trend dashboard created successfully!")