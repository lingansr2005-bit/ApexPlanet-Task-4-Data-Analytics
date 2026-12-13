import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load dataset
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
# Select numerical columns
numeric_df = df.select_dtypes(include="number")
# Calculate correlation
correlation_matrix = numeric_df.corr()
# Display correlation
print("Correlation Matrix:")
print(correlation_matrix)
# Save correlation matrix
correlation_matrix.to_csv("reports/day3_correlation_matrix.csv")
# Create heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Sales Dataset Correlation Heatmap")
plt.tight_layout()
# Save chart
plt.savefig("reports/day3_correlation_heatmap.png")
plt.show()
print("\nCorrelation analysis completed!")