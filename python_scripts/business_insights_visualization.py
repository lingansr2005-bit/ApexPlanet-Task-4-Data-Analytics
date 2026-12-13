import pandas as pd
import matplotlib.pyplot as plt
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

product_col = next(
    (c for c in ["Product", "Product_Name", "Product Name"]
     if c in df.columns), None
)

if sales_col is None:
    print("Sales column not found.")
    print("Available columns:", df.columns.tolist())

else:
    os.makedirs("reports", exist_ok=True)

    # 1. Category-wise revenue
    if category_col:
        category_sales = (
            df.groupby(category_col)[sales_col]
            .sum()
            .sort_values(ascending=False)
        )

        plt.figure(figsize=(9, 5))
        category_sales.plot(kind="bar")
        plt.title("Category-wise Revenue")
        plt.xlabel("Category")
        plt.ylabel("Revenue")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("reports/day6_category_revenue.png")
        plt.show()

    # 2. City-wise revenue
    if city_col:
        city_sales = (
            df.groupby(city_col)[sales_col]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        plt.figure(figsize=(10, 5))
        city_sales.plot(kind="bar")
        plt.title("Top 10 Cities by Revenue")
        plt.xlabel("City")
        plt.ylabel("Revenue")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("reports/day6_city_revenue.png")
        plt.show()

    # 3. Top 10 products
    if product_col:
        product_sales = (
            df.groupby(product_col)[sales_col]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        plt.figure(figsize=(10, 5))
        product_sales.plot(kind="bar")
        plt.title("Top 10 Products by Revenue")
        plt.xlabel("Product")
        plt.ylabel("Revenue")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("reports/day6_top_products.png")
        plt.show()

    print("\nBusiness visualization completed!")