import pandas as pd
import os
# STEP 1: Load Dataset
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
print("Dataset Loaded Successfully!")
# STEP 2: Check Required Columns
required_columns = [
    "Customer_ID",
    "Customer_Name",
    "Gender",
    "Age",
    "City",
    "Order_ID",
    "Total_Sales",
    "Quantity"
]
for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")
# STEP 3: Overall Customer Analysis
total_customers = df["Customer_ID"].nunique()
total_revenue = df["Total_Sales"].sum()
average_customer_revenue = (total_revenue / total_customers)
print("\n========== CUSTOMER OVERVIEW ==========")
print("Total Customers:", total_customers)
print("Total Revenue:", round(total_revenue, 2))
print("Average Revenue Per Customer:",round(average_customer_revenue, 2))
# STEP 4: Customer-wise Revenue Analysis
customer_sales = df.groupby(
    ["Customer_ID", "Customer_Name"]
).agg(
    Total_Revenue=("Total_Sales", "sum"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Quantity=("Quantity", "sum")
).reset_index()
customer_sales = customer_sales.sort_values(by="Total_Revenue",ascending=False)
print("\n========== TOP 10 CUSTOMERS ==========")
print(customer_sales.head(10).to_string(index=False))
# STEP 5: Gender-wise Customer Analysis
gender_analysis = df.groupby("Gender").agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Revenue=("Total_Sales", "sum"),
    Total_Orders=("Order_ID", "nunique")
).reset_index()
print("\n========== GENDER ANALYSIS ==========")
print(gender_analysis.to_string(index=False))
# STEP 6: Age Group Analysis
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 20, 30, 40, 50, 60, 100],
    labels=[
        "Below 20",
        "21-30",
        "31-40",
        "41-50",
        "51-60",
        "Above 60"
    ],
    include_lowest=True
)
age_analysis = df.groupby(
    "Age_Group",
    observed=False
).agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Revenue=("Total_Sales", "sum")
).reset_index()
print("\n========== AGE GROUP ANALYSIS ==========")
print(age_analysis.to_string(index=False))
# STEP 7: City-wise Customer Analysis
city_analysis = df.groupby("City").agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Revenue=("Total_Sales", "sum"),
    Total_Orders=("Order_ID", "nunique")
).reset_index()
city_analysis = city_analysis.sort_values(by="Total_Revenue",ascending=False)
print("\n========== CITY-WISE CUSTOMER ANALYSIS ==========")
print(city_analysis.to_string(index=False))
# STEP 8: Export Results
os.makedirs("reports", exist_ok=True)
customer_sales.to_csv("reports/customer_sales_analysis.csv",index=False)
gender_analysis.to_csv("reports/gender_analysis.csv",index=False)
age_analysis.to_csv("reports/age_group_analysis.csv",index=False)
city_analysis.to_csv("reports/city_customer_analysis.csv",index=False)
# STEP 9: Completion Message
print("\n====================================")
print("CUSTOMER ANALYSIS COMPLETED!")
print("====================================")
print("Generated Reports:")
print("1. customer_sales_analysis.csv")
print("2. gender_analysis.csv")
print("3. age_group_analysis.csv")
print("4. city_customer_analysis.csv")