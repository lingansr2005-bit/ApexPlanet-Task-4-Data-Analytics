import pandas as pd
# Load cleaned dataset
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
# Display column names
print("DATASET COLUMNS")
print("----------------")
for column in df.columns:
    print(column)
# Display data types
print("\nDATA TYPES")
print("----------")
print(df.dtypes)
# Display first five rows
print("\nFIRST FIVE ROWS")
print("----------------")
print(df.head())
# Display dataset information
print("\nDATASET INFORMATION")
print("-------------------")
print(df.info())