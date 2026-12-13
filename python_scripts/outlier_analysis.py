import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
numeric_columns = df.select_dtypes(include="number").columns
print("Outlier Analysis Results")
for column in numeric_columns:

 data = df[column].dropna()
# Calculate quartiles
Q1 = data.quantile(0.25)
Q3 = data.quantile(0.75)
# Calculate IQR
IQR = Q3 - Q1
# Calculate boundaries
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
# Identify outliers
outliers = data[(data < lower_limit) | (data > upper_limit)]
print("\nColumn:", column)
print("Total Values:", len(data))
print("Outliers Found:", len(outliers))
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)
if "Total_Sales" in df.columns:
    plt.figure(figsize=(9, 5))
    plt.boxplot(df["Total_Sales"].dropna())
    plt.title("Total Sales - Outlier Detection")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("reports/day3_sales_outlier_boxplot.png")
    plt.show()
print("\nOutlier analysis completed!")