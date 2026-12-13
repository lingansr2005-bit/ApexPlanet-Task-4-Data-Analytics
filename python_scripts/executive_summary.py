import pandas as pd
import os

# Load dataset
file_path = "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
df = pd.read_excel(file_path)

# Identify columns
sales_col = next(
    (c for c in ["Total_Sales", "Total Sales", "Sales", "Revenue"]
     if c in df.columns), None
)

category_col = next(
    (c for c in ["Category", "Product_Category", "Product Category"]
     if c in df.columns), None
)

city_col = next(
    (c for c in ["City", "Customer_City", "Customer City"]
     if c in df.columns), None
)

if sales_col is None:
    print("Sales column not found.")
    print("Available columns:", df.columns.tolist())

else:
    total_revenue = df[sales_col].sum()
    total_transactions = len(df)

    average_transaction_value = (
        total_revenue / total_transactions
        if total_transactions else 0
    )

    summary = []

    summary.append("EXECUTIVE SALES SUMMARY")
    summary.append("=======================")

    summary.append(
        f"Total Revenue: {total_revenue:,.2f}"
    )

    summary.append(
        f"Total Transactions: {total_transactions}"
    )

    summary.append(
        f"Average Transaction Value: {average_transaction_value:,.2f}"
    )

    if category_col:
        category_sales = df.groupby(category_col)[sales_col].sum()

        summary.append(
            f"Best Performing Category: {category_sales.idxmax()}"
        )

    if city_col:
        city_sales = df.groupby(city_col)[sales_col].sum()

        summary.append(
            f"Highest Revenue City: {city_sales.idxmax()}"
        )

    summary.append("")
    summary.append("BUSINESS RECOMMENDATIONS")
    summary.append("------------------------")
    summary.append("Focus on high-performing product categories.")
    summary.append("Improve marketing in low-performing locations.")
    summary.append("Develop customer retention strategies.")
    summary.append("Monitor revenue and sales performance regularly.")

    # Display summary
    print("\n".join(summary))

    # Save summary as text file
    os.makedirs("reports", exist_ok=True)

    with open(
        "reports/day6_executive_summary.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write("\n".join(summary))

    print("\nExecutive summary saved successfully!")