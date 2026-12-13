import pandas as pd
import matplotlib.pyplot as plt
# Load cleaned dataset
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
# Convert sales to numeric
df["Total_Sales"] = pd.to_numeric(df["Total_Sales"], errors="coerce")
# Remove missing values
df = df.dropna(subset=["Category", "Total_Sales"])
# Select the two largest categories
top_categories = df["Category"].value_counts().head(2).index
# Calculate average sales
average_sales = (df[df["Category"].isin(top_categories)].groupby("Category")["Total_Sales"].mean())
# Display results
print("Average Sales by Category:")
print(average_sales)
# Create bar chart
plt.figure(figsize=(9, 5))
average_sales.plot(kind="bar")
plt.title("Average Sales Comparison Between Categories")
plt.xlabel("Product Category")
plt.ylabel("Average Sales")
plt.xticks(rotation=0)
plt.tight_layout()
# Save chart
plt.savefig("reports/day3_category_comparison.png")
plt.show()
print("\nChart saved successfully!")