import pandas as pd
from scipy import stats
# STEP 1: Load Dataset
df = pd.read_excel("data/ApexPlanet_cleaned_Sales_Dataset.xlsx")
print("Dataset Loaded Successfully!")
# STEP 2: Separate Electronics and Fashion
electronics = df[
    df["Category"] == "Electronics"
]["Total_Sales"]
fashion = df[
    df["Category"] == "Fashion"
]["Total_Sales"]
# STEP 3: Display Sample Information
print("\nElectronics Records:", len(electronics))
print("Fashion Records:", len(fashion))
print("Electronics Average Sales:",electronics.mean())
print("Fashion Average Sales:",fashion.mean())
# STEP 4: Define Hypotheses
print("\nNULL HYPOTHESIS (H0):")
print("There is no significant difference in average sales.")
print("\nALTERNATIVE HYPOTHESIS (H1):")
print("There is a significant difference in average sales.")
# STEP 5: Perform Independent Samples T-test
t_statistic, p_value = stats.ttest_ind(
    electronics,
    fashion,
    equal_var=False,
    nan_policy="omit")
# STEP 6: Display Results
print("\n========== T-TEST RESULTS ==========")
print("T-Statistic:", t_statistic)
print("P-Value:", p_value)
# STEP 7: Statistical Decision
alpha = 0.05
if p_value < alpha:
    print("\nDecision: Reject Null Hypothesis")
    print("There is statistical evidence of a difference ""in average sales between the two categories.")
else:
    print("\nDecision: Fail to Reject Null Hypothesis")
    print("There is insufficient statistical evidence ""of a difference in average sales.")

print("\nHypothesis Testing Completed!")