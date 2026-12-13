import pandas as pd
import os

# Load cleaned dataset
file_path = "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
df = pd.read_excel(file_path)

# Identify required columns
customer_col = next(
    (c for c in ["Customer_ID", "Customer ID", "CustomerID"]
     if c in df.columns), None
)

sales_col = next(
    (c for c in ["Total_Sales", "Total Sales", "Sales", "Revenue"]
     if c in df.columns), None
)

if customer_col is None or sales_col is None:
    print("Required columns not found.")
    print("Available columns:", df.columns.tolist())

else:
    # Calculate customer revenue
    customer_revenue = (
        df.groupby(customer_col)[sales_col]
        .sum()
        .reset_index()
    )

    customer_revenue.rename(
        columns={sales_col: "Customer_Revenue"},
        inplace=True
    )

    # Calculate total business revenue
    total_revenue = customer_revenue["Customer_Revenue"].sum()

    # Calculate revenue contribution
    customer_revenue["Revenue_Contribution_Percentage"] = (
        customer_revenue["Customer_Revenue"]
        / total_revenue * 100
    )

    # Sort customers by revenue
    customer_revenue = customer_revenue.sort_values(
        by="Customer_Revenue",
        ascending=False
    )

    # Select top 10 customers
    top_10 = customer_revenue.head(10)

    # Calculate top 10 revenue contribution
    top_10_revenue = top_10["Customer_Revenue"].sum()

    top_10_percentage = (
        top_10_revenue / total_revenue * 100
        if total_revenue != 0 else 0
    )

    # Display results
    print("\nCUSTOMER REVENUE CONTRIBUTION")
    print("-----------------------------")

    print("Total Business Revenue:", round(total_revenue, 2))

    print("\nTop 10 Customers:")
    print(top_10)

    print("\nTop 10 Customer Revenue:",
          round(top_10_revenue, 2))

    print("Top 10 Revenue Contribution:",
          round(top_10_percentage, 2), "%")

    # Save results
    os.makedirs("reports", exist_ok=True)

    customer_revenue.to_csv(
        "reports/day5_customer_revenue_contribution.csv",
        index=False
    )

    top_10.to_csv(
        "reports/day5_top_10_customers.csv",
        index=False
    )

    print("\nAnalysis completed successfully!")