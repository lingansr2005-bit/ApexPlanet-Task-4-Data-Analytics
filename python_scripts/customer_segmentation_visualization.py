import pandas as pd
import matplotlib.pyplot as plt

# Load RFM analysis results
rfm = pd.read_csv(
    "reports/day5_rfm_analysis.csv"
)

# Check customer segments
print("CUSTOMER SEGMENT COUNTS")
print(rfm["Customer_Segment"].value_counts())

# Calculate segment distribution
segment_counts = rfm["Customer_Segment"].value_counts()

# Calculate average spending by segment
segment_spending = rfm.groupby(
    "Customer_Segment"
)["Monetary"].mean()

# Calculate total spending by segment
total_spending = rfm.groupby(
    "Customer_Segment"
)["Monetary"].sum()

# Create customer distribution chart
plt.figure(figsize=(8, 5))

segment_counts.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Customer Segment Distribution")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/day5_customer_segment_distribution.png"
)

plt.show()

# Create average spending chart
plt.figure(figsize=(8, 5))

segment_spending.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Average Spending by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Average Spending")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/day5_average_spending_by_segment.png"
)

plt.show()

# Create total spending chart
plt.figure(figsize=(8, 5))

total_spending.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Total Revenue by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Revenue")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/day5_total_spending_by_segment.png"
)

plt.show()

# Export segment summary
summary = pd.DataFrame({
    "Customer_Count": segment_counts,
    "Average_Spending": segment_spending,
    "Total_Spending": total_spending
})

summary.to_csv(
    "reports/day5_customer_segment_summary.csv"
)

print("\nCustomer segmentation visualization completed!")