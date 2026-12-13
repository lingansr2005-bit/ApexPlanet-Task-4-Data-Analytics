import pandas as pd
import os

# Load dataset
file_path = "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
df = pd.read_excel(file_path)

# Identify customer and order columns
customer_col = next(
    (c for c in ["Customer_ID", "Customer ID", "CustomerID"]
     if c in df.columns), None
)

order_col = next(
    (c for c in ["Order_ID", "Order ID", "OrderID"]
     if c in df.columns), None
)

if customer_col is None:
    print("Customer ID column not found.")

else:
    # Calculate purchase frequency
    if order_col:
        frequency = df.groupby(customer_col)[order_col].nunique()
        print("Frequency calculated using unique orders.")

    else:
        frequency = df.groupby(customer_col).size()
        print("Order ID not found.")
        print("Frequency uses transaction rows as an approximation.")

    # Create customer summary
    customer_summary = frequency.reset_index()
    customer_summary.columns = [
        "Customer_ID",
        "Purchase_Frequency"
    ]

    # Classify customers
    customer_summary["Customer_Type"] = customer_summary[
        "Purchase_Frequency"
    ].apply(
        lambda x: "Repeat Customer" if x > 1
        else "One-Time Customer"
    )

    # Calculate customer statistics
    total_customers = len(customer_summary)

    repeat_customers = (
        customer_summary["Customer_Type"] == "Repeat Customer"
    ).sum()

    one_time_customers = (
        customer_summary["Customer_Type"] == "One-Time Customer"
    ).sum()

    repeat_percentage = (
        repeat_customers / total_customers * 100
        if total_customers > 0 else 0
    )

    # Display results
    print("\nREPEAT CUSTOMER ANALYSIS")
    print("------------------------")

    print("Total Customers:", total_customers)
    print("Repeat Customers:", repeat_customers)
    print("One-Time Customers:", one_time_customers)

    print("Repeat Customer Percentage:",
          round(repeat_percentage, 2), "%")

    print("\nTop 10 Customers:")
    print(
        customer_summary.sort_values(
            by="Purchase_Frequency",
            ascending=False
        ).head(10)
    )

    # Save results
    os.makedirs("reports", exist_ok=True)

    customer_summary.to_csv(
        "reports/day5_repeat_customer_analysis.csv",
        index=False
    )

    print("\nAnalysis completed successfully!")