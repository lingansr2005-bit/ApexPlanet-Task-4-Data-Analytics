import pandas as pd

# Load cleaned dataset
df = pd.read_excel(
    "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Convert sales column
df["Total_Sales"] = pd.to_numeric(
    df["Total_Sales"], errors="coerce"
)

# Remove missing customer and sales values
df = df.dropna(
    subset=["Customer_ID", "Total_Sales"]
)

# Group data by customer
customer_analysis = df.groupby(
    "Customer_ID"
).agg(
    Total_Spending=("Total_Sales", "sum"),
    Total_Orders=("Total_Sales", "count"),
    Average_Order_Value=("Total_Sales", "mean")
)

# Sort customers by spending
customer_analysis = customer_analysis.sort_values(
    by="Total_Spending",
    ascending=False
)

# Display customer analysis
print("\nCUSTOMER PURCHASE ANALYSIS")
print(customer_analysis.head(10))

# Display overall customer statistics
print("\nOVERALL CUSTOMER STATISTICS")
print("----------------------------")

print(
    "Total Customers:",
    customer_analysis.shape[0]
)

print(
    "Average Customer Spending:",
    customer_analysis["Total_Spending"].mean()
)

print(
    "Highest Customer Spending:",
    customer_analysis["Total_Spending"].max()
)

# Export results
customer_analysis.to_csv(
    "reports/day5_customer_purchase_analysis.csv"
)

# Export top 10 customers
customer_analysis.head(10).to_csv(
    "reports/day5_top_10_customers.csv"
)

print("\nCustomer purchase analysis completed!")