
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

# Find patients having Converted records
converted_ids = df.loc[
    df["Group"] == "Converted", "Subject ID"
].unique()

# Get all visits of those patients
result = df[df["Subject ID"].isin(converted_ids)].copy()

result = result.sort_values(["Subject ID", "Visit"])

columns = [
    "Subject ID", "MRI ID", "Group",
    "Visit", "MR Delay", "Age", "MMSE", "CDR"
]

result = result[columns]

print("TOTAL CONVERTED PATIENTS:", len(converted_ids))
print("TOTAL RECORDS OF THESE PATIENTS:", len(result))

print("\nCOMPLETE VISIT-WISE HISTORY:")
print(result.to_string(index=False))

output = os.path.join(base, "OASIS_converted_transition_analysis.csv")
result.to_csv(output, index=False)

print("\nTransition analysis report saved successfully!")
