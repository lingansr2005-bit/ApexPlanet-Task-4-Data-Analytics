import pandas as pd
import os
# STEP 1: Load Dataset
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
print("Dataset Loaded Successfully!")
# STEP 2: Check Required Columns
required_columns = [
    "City",
    "Order_ID",
    "Customer_ID",
    "Total_Sales",
    "Quantity"
]
for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")
# STEP 3: Overall Geographical Overview
total_cities = df["City"].nunique()
total_revenue = df["Total_Sales"].sum()
print("\n========== GEOGRAPHICAL OVERVIEW ==========")
print("Total Cities:", total_cities)
print("Total Revenue:", round(total_revenue, 2))
# STEP 4: City-wise Revenue Analysis
city_sales = df.groupby("City").agg(
    Total_Revenue=("Total_Sales", "sum"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Customers=("Customer_ID", "nunique"),
    Total_Quantity=("Quantity", "sum")
).reset_index()
city_sales = city_sales.sort_values(by="Total_Revenue",ascending=False)
print("\n========== CITY-WISE SALES ==========")
print(city_sales.to_string(index=False))
# STEP 5: City Revenue Contribution
city_sales["Revenue_Percentage"] = (city_sales["Total_Revenue"] / total_revenue) * 100
print("\n========== CITY REVENUE CONTRIBUTION ==========")
print(city_sales.to_string(index=False))
# STEP 6: Identify Top 5 Cities
top_5_cities = city_sales.head(5)
print("\n========== TOP 5 CITIES ==========")
print(top_5_cities.to_string(index=False))
# STEP 7: Identify Lowest Performing Cities
lowest_5_cities = city_sales.tail(5).sort_values(by="Total_Revenue")
print("\n========== LOWEST 5 CITIES ==========")
print(lowest_5_cities.to_string(index=False))
# STEP 8: Identify Highest Revenue City
top_city = city_sales.iloc[0]
print("\n========== TOP PERFORMING CITY ==========")
print("City:", top_city["City"])
print("Revenue:", round(top_city["Total_Revenue"], 2))
print("Revenue Contribution:",round(top_city["Revenue_Percentage"], 2),"%")
# STEP 9: Export Results
os.makedirs("reports", exist_ok=True)
city_sales.to_csv("reports/geographical_sales_analysis.csv",index=False)
top_5_cities.to_csv("reports/top_5_cities.csv",index=False)
lowest_5_cities.to_csv("reports/lowest_5_cities.csv",index=False)
# STEP 10: Completion Message
print("\n====================================")
print("GEOGRAPHICAL ANALYSIS COMPLETED!")
print("====================================")
print("Generated Files:")
print("1. geographical_sales_analysis.csv")
print("2. top_5_cities.csv")
print("3. lowest_5_cities.csv")