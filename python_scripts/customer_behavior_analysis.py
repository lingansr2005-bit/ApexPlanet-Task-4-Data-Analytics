import pandas as pd
import os

# Load the cleaned dataset
file_path = "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"

df = pd.read_excel(file_path)

# Display available columns
print("Dataset Columns:")
print(df.columns.tolist())

# Identify required columns
customer_col = next(
    (c for c in ["Customer_ID", "Customer ID", "CustomerID"]
     if c in df.columns), None
)

category_col = next(
    (c for c in ["Category", "Product_Category", "Product Category"]
     if c in df.columns), None
)

sales_col = next(
    (c for c in ["Total_Sales", "Total Sales", "Sales", "Revenue"]
     if c in df.columns), None
)

# Check required columns
if not customer_col or not category_col or not sales_col:
    print("\nRequired columns were not found.")
    print("Please check the column names displayed above.")

else:
    # Customer spending by category
    customer_category = (
        df.groupby([customer_col, category_col])[sales_col]
        .sum()
        .reset_index()
    )

    customer_category.rename(
        columns={sales_col: "Category_Spending"},
        inplace=True
    )

    # Category performance
    category_summary = (
        df.groupby(category_col)
        .agg(
            Total_Revenue=(sales_col, "sum"),
            Total_Transactions=(sales_col, "count"),
            Unique_Customers=(customer_col, "nunique")
        )
        .reset_index()
    )

    # Sort categories by revenue
    category_summary = category_summary.sort_values(
        by="Total_Revenue",
        ascending=False
    )

    # Create output folder
    os.makedirs("reports", exist_ok=True)

    # Export results
    customer_category.to_csv(
        "reports/day5_customer_category_analysis.csv",
        index=False
    )

    category_summary.to_csv(
        "reports/day5_customer_behavior_summary.csv",
        index=False
    )

    print("\nCUSTOMER BEHAVIOUR ANALYSIS")
    print("---------------------------")

    print("\nCustomer Spending by Category:")
    print(customer_category.head(10))

    print("\nCategory Performance:")
    print(category_summary)

    print("\nAnalysis completed successfully!")