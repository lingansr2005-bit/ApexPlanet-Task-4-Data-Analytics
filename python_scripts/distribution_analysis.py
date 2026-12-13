import pandas as pd
import matplotlib.pyplot as plt
# Load cleaned dataset
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
# Convert Total_Sales to numeric
df["Total_Sales"] = pd.to_numeric(df["Total_Sales"], errors="coerce")
# Remove missing values
sales = df["Total_Sales"].dropna()
# Calculate statistical measures
print("SALES DISTRIBUTION ANALYSIS")
print("---------------------------")
print("Mean:", sales.mean())
print("Median:", sales.median())
print("Standard Deviation:", sales.std())
print("Minimum:", sales.min())
print("Maximum:", sales.max())
print("Skewness:", sales.skew())
# Create histogram
plt.figure(figsize=(10, 6))
plt.hist(sales, bins=20, edgecolor="black")
plt.title("Distribution of Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")
plt.tight_layout()
# Save histogram
plt.savefig("reports/day3_sales_distribution.png")
plt.show()
print("\nDistribution analysis completed!")