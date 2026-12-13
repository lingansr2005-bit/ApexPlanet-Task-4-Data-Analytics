import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
file_path = "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
df = pd.read_excel(file_path)

# Identify columns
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
    # Calculate total spending per customer
    customer_spending = (
        df.groupby(customer_col)[sales_col]
        .sum()
        .reset_index()
    )

    customer_spending.columns = [
        "Customer_ID",
        "Total_Spending"
    ]

    # Divide customers into three spending groups
    customer_spending["Spending_Group"] = pd.qcut(
        customer_spending["Total_Spending"].rank(method="first"),
        q=3,
        labels=["Low Spending", "Medium Spending", "High Spending"]
    )

    # Count customers in each group
    spending_summary = (
        customer_spending["Spending_Group"]
        .value_counts()
        .sort_index()
    )

    print("\nCUSTOMER SPENDING DISTRIBUTION")
    print("--------------------------------")
    print(spending_summary)

    # Save reports
    os.makedirs("reports", exist_ok=True)

    customer_spending.to_csv(
        "reports/day5_customer_spending_details.csv",
        index=False
    )

    spending_summary.to_csv(
        "reports/day5_customer_spending_summary.csv"
    )

    # Create visualization
    plt.figure(figsize=(8, 5))

    spending_summary.plot(kind="bar")

    plt.title("Customer Spending Distribution")
    plt.xlabel("Spending Group")
    plt.ylabel("Number of Customers")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        "reports/day5_customer_spending_distribution.png"
    )

    plt.show()

    print("\nAnalysis completed successfully!")