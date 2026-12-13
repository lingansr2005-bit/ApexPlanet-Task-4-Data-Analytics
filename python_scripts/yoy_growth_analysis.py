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

# Convert columns
df[date_column] = pd.to_datetime(
    df[date_column], errors="coerce"
)

df["Total_Sales"] = pd.to_numeric(
    df["Total_Sales"], errors="coerce"
)

df = df.dropna(subset=[date_column, "Total_Sales"])

# Extract year and month
df["Year"] = df[date_column].dt.year
df["Month"] = df[date_column].dt.month

# Calculate monthly revenue by year
monthly_revenue = df.pivot_table(
    index="Month",
    columns="Year",
    values="Total_Sales",
    aggfunc="sum"
)

# Calculate YoY growth
years = sorted(monthly_revenue.columns)

if len(years) < 2:
    print("At least two years of data are required.")
else:
    current_year = years[-1]
    previous_year = years[-2]

    results = pd.DataFrame({
        "Previous_Year_Revenue": monthly_revenue[previous_year],
        "Current_Year_Revenue": monthly_revenue[current_year]
    })

    results["YoY_Growth_Percentage"] = (
        (results["Current_Year_Revenue"]
         - results["Previous_Year_Revenue"])
        / results["Previous_Year_Revenue"]
    ) * 100

    print("\nYEAR-OVER-YEAR GROWTH ANALYSIS")
    print(results.round(2))

    # Export results
    results.to_csv(
        "reports/day4_yoy_growth_analysis.csv"
    )

    # Create chart
    plt.figure(figsize=(10, 5))

    results["YoY_Growth_Percentage"].plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title("Year-over-Year Revenue Growth")
    plt.xlabel("Month")
    plt.ylabel("Growth Percentage (%)")
    plt.axhline(y=0, linestyle="--")
    plt.tight_layout()

    plt.savefig(
        "reports/day4_yoy_growth_chart.png"
    )

    plt.show()

    print("\nYoY analysis completed!")