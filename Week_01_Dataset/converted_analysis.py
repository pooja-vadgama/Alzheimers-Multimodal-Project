
import os
import pandas as pd

base = input("Enter OASIS_2 dataset folder path: ").strip().strip('"')

if not os.path.isdir(base):
    print("Dataset folder not found!")
    exit()

excel = os.path.join(
    base,
    "oasis_longitudinal_demographics-8d83e569fa2e2d30.xlsx"
)

df = pd.read_excel(excel)

converted_ids = df.loc[
    df["Group"] == "Converted", "Subject ID"
].unique()

result = df[df["Subject ID"].isin(converted_ids)].copy()
result = result.sort_values(["Subject ID", "Visit"])

summary = result.groupby("Subject ID").agg(
    First_CDR=("CDR", "first"),
    Last_CDR=("CDR", "last"),
    Total_Visits=("CDR", "count")
).reset_index()

summary["CDR_Change"] = summary["Last_CDR"] - summary["First_CDR"]

summary["CDR_Status"] = summary["CDR_Change"].apply(
    lambda x: "Increased" if x > 0
    else "Decreased" if x < 0
    else "No Change"
)

print("TOTAL PATIENTS:", len(summary))
print("\nCDR TRANSITION SUMMARY:")
print(summary.to_string(index=False))

print("\nCDR STATUS COUNTS:")
print(summary["CDR_Status"].value_counts())

output = os.path.join(base, "OASIS_CDR_transition_analysis.csv")
summary.to_csv(output, index=False)

print("\nCDR analysis report saved successfully!")
