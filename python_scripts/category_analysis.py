import pandas as pd
import os
# STEP 1: Load Dataset
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
print("Dataset Loaded Successfully!")
# STEP 2: Check Dataset Information
print("\nDataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
# STEP 3: Check Required Columns
required_columns = ["Category", "Product", "Total_Sales", "Quantity"]
for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")
# STEP 4: Category-wise Revenue Analysis
category_sales = df.groupby("Category").agg(
    Total_Revenue=("Total_Sales", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order_ID", "nunique")
).reset_index()
category_sales = category_sales.sort_values(by="Total_Revenue",ascending=False)
print("\n========== CATEGORY-WISE SALES ==========")
print(category_sales.to_string(index=False))
# STEP 5: Calculate Category Revenue Percentage
total_revenue = df["Total_Sales"].sum()
category_sales["Revenue_Percentage"] = (category_sales["Total_Revenue"] / total_revenue) * 100
print("\n========== CATEGORY REVENUE PERCENTAGE ==========")
print(category_sales.to_string(index=False))
# STEP 6: Product-wise Revenue Analysis
product_sales = df.groupby("Product").agg(
    Total_Revenue=("Total_Sales", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order_ID", "nunique")
).reset_index()
product_sales = product_sales.sort_values(by="Total_Revenue",ascending=False)
print("\n========== PRODUCT-WISE SALES ==========")
print(product_sales.to_string(index=False))
# STEP 7: Identify Top 5 Products
top_5_products = product_sales.head(5)
print("\n========== TOP 5 PRODUCTS ==========")
print(top_5_products.to_string(index=False))
# STEP 8: Identify Highest Revenue Category
top_category = category_sales.iloc[0]
print("\n========== TOP PERFORMING CATEGORY ==========")
print("Category:", top_category["Category"])
print("Revenue:", round(top_category["Total_Revenue"], 2))
print("Revenue Contribution:",round(top_category["Revenue_Percentage"], 2),"%")
# STEP 9: Identify Highest Revenue Product
top_product = product_sales.iloc[0]
print("\n========== TOP PERFORMING PRODUCT ==========")
print("Product:", top_product["Product"])
print("Revenue:", round(top_product["Total_Revenue"], 2))
# STEP 10: Export Analysis Results
os.makedirs("reports", exist_ok=True)
category_sales.to_csv("reports/category_sales_analysis.csv",index=False)
product_sales.to_csv("reports/product_sales_analysis.csv",index=False)
top_5_products.to_csv("reports/top_5_products.csv",index=False)
print("\n====================================")
print("CATEGORY ANALYSIS COMPLETED!")
print("====================================")

print("Generated Files:")

print("1. category_sales_analysis.csv")
print("2. product_sales_analysis.csv")
print("3. top_5_products.csv")