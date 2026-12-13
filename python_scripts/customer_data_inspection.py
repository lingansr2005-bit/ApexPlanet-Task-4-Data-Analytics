import pandas as pd

# Load cleaned dataset
df = pd.read_excel(
    "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Display column names
print("DATASET COLUMNS")
print("----------------")

print(df.columns.tolist())

# Check important customer columns
possible_columns = [
    "Customer_ID",
    "Customer ID",
    "Order_Date",
    "Order Date",
    "Total_Sales"
]

print("\nIMPORTANT COLUMN CHECK")
print("----------------------")

for column in possible_columns:
    if column in df.columns:
        print(column, "FOUND")
    else:
        print(column, "NOT FOUND")

# Display sample records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Display dataset shape
print("\nDATASET SHAPE")
print(df.shape)