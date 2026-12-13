import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
file_path = "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
df = pd.read_excel(file_path)

# Identify customer column
customer_col = next(
    (c for c in ["Customer_ID", "Customer ID", "CustomerID"]
     if c in df.columns), None
)

# Identify order column
order_col = next(
    (c for c in ["Order_ID", "Order ID", "OrderID"]
     if c in df.columns), None
)

if customer_col is None:
    print("Customer ID column not found.")
    print("Available columns:", df.columns.tolist())

else:
    # Calculate purchase frequency
    if order_col:
        frequency = df.groupby(customer_col)[order_col].nunique()
    else:
        frequency = df.groupby(customer_col).size()

    # Classify customers
    customer_type = frequency.apply(
        lambda x: "Repeat Customer" if x > 1
        else "One-Time Customer"
    )

    # Count customer types
    summary = customer_type.value_counts()

    # Calculate percentages
    percentages = summary / summary.sum() * 100

    print("\nCUSTOMER PURCHASE FREQUENCY")
    print("---------------------------")
    print(summary)
    print("\nCustomer Percentages:")
    print(percentages.round(2))

    # Create reports folder
    os.makedirs("reports", exist_ok=True)

    # Save summary
    result = pd.DataFrame({
        "Customer_Type": summary.index,
        "Customer_Count": summary.values,
        "Percentage": percentages.values
    })

    result.to_csv(
        "reports/day5_customer_frequency_summary.csv",
        index=False
    )

    # Create chart
    plt.figure(figsize=(8, 5))

    summary.plot(kind="bar")

    plt.title("Customer Purchase Frequency")
    plt.xlabel("Customer Type")
    plt.ylabel("Number of Customers")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        "reports/day5_customer_frequency_chart.png"
    )

    plt.show()

    print("\nAnalysis completed successfully!")