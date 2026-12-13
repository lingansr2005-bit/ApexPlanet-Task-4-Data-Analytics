import pandas as pd

# Load cleaned dataset
df = pd.read_excel(
    "data/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Identify columns
customer_candidates = [
    "Customer_ID", "Customer ID", "CustomerID"
]

date_candidates = [
    "Order_Date", "Order Date", "Date", "OrderDate"
]

customer_col = next(
    (c for c in customer_candidates if c in df.columns),
    None
)

date_col = next(
    (c for c in date_candidates if c in df.columns),
    None
)

sales_col = "Total_Sales"

# Validate columns
if customer_col is None or date_col is None:
    raise ValueError(
        f"Required columns not found. Available columns: {df.columns.tolist()}"
    )

if sales_col not in df.columns:
    raise ValueError("Total_Sales column not found.")

# Convert data types
df[date_col] = pd.to_datetime(
    df[date_col], errors="coerce"
)

df[sales_col] = pd.to_numeric(
    df[sales_col], errors="coerce"
)

# Remove missing values
df = df.dropna(
    subset=[customer_col, date_col, sales_col]
)

# Set analysis date
analysis_date = df[date_col].max() + pd.Timedelta(days=1)

# Calculate RFM metrics
rfm = df.groupby(customer_col).agg(
    Recency=(date_col, lambda x:
             (analysis_date - x.max()).days),
    Frequency=(sales_col, "count"),
    Monetary=(sales_col, "sum")
)

# Calculate RFM scores
# Higher recency score means a more recent purchase
rfm["R_Score"] = (
    rfm["Recency"].rank(pct=True, ascending=False) * 5
).apply(lambda x: min(5, int(x) + 1))

rfm["F_Score"] = (
    rfm["Frequency"].rank(pct=True) * 5
).apply(lambda x: min(5, int(x) + 1))

rfm["M_Score"] = (
    rfm["Monetary"].rank(pct=True) * 5
).apply(lambda x: min(5, int(x) + 1))

# Calculate total RFM score
rfm["RFM_Score"] = (
    rfm["R_Score"]
    + rfm["F_Score"]
    + rfm["M_Score"]
)

# Create customer segments
def customer_segment(score):
    if score >= 13:
        return "High Value"
    elif score >= 9:
        return "Regular"
    else:
        return "Low Value"

rfm["Customer_Segment"] = (
    rfm["RFM_Score"].apply(customer_segment)
)

# Display results
print("\nRFM CUSTOMER ANALYSIS")
print(rfm.head(10))

print("\nCUSTOMER SEGMENT COUNTS")
print(rfm["Customer_Segment"].value_counts())

# Export results
rfm.to_csv(
    "reports/day5_rfm_analysis.csv"
)

print("\nRFM analysis completed successfully!")