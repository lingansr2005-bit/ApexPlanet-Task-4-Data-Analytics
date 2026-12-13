import pandas as pd
import os

# Load cleaned dataset
file_path = "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
df = pd.read_excel(file_path)

# Identify important columns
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

customer_col = next(
    (c for c in ["Customer_ID", "Customer ID", "CustomerID"]
     if c in df.columns), None
)

order_col = next(
    (c for c in ["Order_ID", "Order ID", "OrderID"]
     if c in df.columns), None
)

if sales_col is None:
    print("Sales column not found.")
    print("Available columns:", df.columns.tolist())

else:
    total_revenue = df[sales_col].sum()

    total_orders = (
        df[order_col].nunique()
        if order_col else len(df)
    )

    average_order_value = (
        total_revenue / total_orders
        if total_orders else 0
    )

    print("\nBUSINESS INSIGHTS")
    print("-----------------")

    print("Total Revenue:", round(total_revenue, 2))
    print("Total Orders:", total_orders)
    print("Average Order Value:", round(average_order_value, 2))

    if category_col:
        category_sales = df.groupby(category_col)[sales_col].sum()
        print("\nBest Performing Category:")
        print(category_sales.idxmax())
        print("Revenue:", round(category_sales.max(), 2))

    if city_col:
        city_sales = df.groupby(city_col)[sales_col].sum()
        print("\nHighest Revenue City:")
        print(city_sales.idxmax())
        print("Revenue:", round(city_sales.max(), 2))

    if customer_col:
        customer_sales = df.groupby(customer_col)[sales_col].sum()
        print("\nHighest Spending Customer:")
        print(customer_sales.idxmax())
        print("Revenue:", round(customer_sales.max(), 2))

    # Save business insights
    os.makedirs("reports", exist_ok=True)

    insights = {
        "Metric": [
            "Total Revenue",
            "Total Orders",
            "Average Order Value"
        ],
        "Value": [
            total_revenue,
            total_orders,
            average_order_value
        ]
    }

    pd.DataFrame(insights).to_csv(
        "reports/day6_business_insights.csv",
        index=False
    )

    print("\nBusiness insights saved successfully!")