import pandas as pd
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

if sales_col is None:
    print("Sales column not found.")
    print("Available columns:", df.columns.tolist())

else:
    recommendations = []

    # Category recommendations
    if category_col:
        category_sales = (
            df.groupby(category_col)[sales_col]
            .sum()
            .sort_values(ascending=False)
        )

        best_category = category_sales.idxmax()
        worst_category = category_sales.idxmin()

        recommendations.append(
            f"Promote the best-performing category: {best_category}."
        )

        recommendations.append(
            f"Investigate the sales performance of: {worst_category}."
        )

    # City recommendations
    if city_col:
        city_sales = (
            df.groupby(city_col)[sales_col]
            .sum()
            .sort_values(ascending=False)
        )

        best_city = city_sales.idxmax()
        worst_city = city_sales.idxmin()

        recommendations.append(
            f"Maintain strong customer engagement in {best_city}."
        )

        recommendations.append(
            f"Explore marketing opportunities in {worst_city}."
        )

    # Display recommendations
    print("\nSALES BUSINESS RECOMMENDATIONS")
    print("------------------------------")

    for number, recommendation in enumerate(
        recommendations, start=1
    ):
        print(f"{number}. {recommendation}")

    # Save recommendations
    os.makedirs("reports", exist_ok=True)

    pd.DataFrame({
        "Business_Recommendations": recommendations
    }).to_csv(
        "reports/day6_sales_recommendations.csv",
        index=False
    )

    print("\nRecommendations saved successfully!")