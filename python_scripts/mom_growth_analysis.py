import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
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
    raise ValueError("Date column not found.")

# Convert date and sales columns
df[date_column] = pd.to_datetime(
    df[date_column], errors="coerce"
)

df["Total_Sales"] = pd.to_numeric(
    df["Total_Sales"], errors="coerce"
)

df = df.dropna(subset=[date_column, "Total_Sales"])

# Extract month
df["Month"] = df[date_column].dt.to_period("M")

# Calculate monthly revenue
monthly_revenue = (
    df.groupby("Month")["Total_Sales"]
    .sum()
)

# Calculate previous month's revenue
previous_revenue = monthly_revenue.shift(1)

# Calculate MoM growth percentage
mom_growth = (
    (monthly_revenue - previous_revenue)
    / previous_revenue
) * 100

# Create results table
results = pd.DataFrame({
    "Revenue": monthly_revenue,
    "Previous_Month_Revenue": previous_revenue,
    "MoM_Growth_Percentage": mom_growth
})

# Display results
print("\nMONTH-OVER-MONTH GROWTH ANALYSIS")
print(results.round(2))

# Export results
results.to_csv(
    "reports/day4_mom_growth_analysis.csv"
)

# Create growth chart
plt.figure(figsize=(12, 5))

mom_growth.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Month-over-Month Revenue Growth")
plt.xlabel("Month")
plt.ylabel("Growth Percentage (%)")
plt.xticks(rotation=45)
plt.axhline(y=0, linestyle="--")

plt.tight_layout()

plt.savefig(
    "reports/day4_mom_growth_chart.png"
)

plt.show()

print("\nMoM growth analysis completed!")