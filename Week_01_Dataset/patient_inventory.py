
import os
import pandas as pd

base = input("Enter OASIS_2 dataset folder path: ").strip().strip('"')

if not os.path.isdir(base):
    print("Dataset folder not found!")
    exit()

file = os.path.join(
    base,
    "oasis_longitudinal_demographics-8d83e569fa2e2d30.xlsx"
)

if not os.path.isfile(file):
    print("Excel file not found!")
    exit()

df = pd.read_excel(file)

# Patient-wise longitudinal summary
summary = df.groupby("Subject ID").agg(
    Total_Visits=("MRI ID", "count"),
    MRI_IDs=("MRI ID", lambda x: ", ".join(x.astype(str))),
    Disease_Groups=("Group", lambda x: ", ".join(x.astype(str).unique())),
    Visit_Numbers=("Visit", lambda x: ", ".join(x.astype(str))),
    MR_Delays_Days=("MR Delay", lambda x: ", ".join(x.astype(str)))
).reset_index()

summary["Multiple_Visits"] = summary["Total_Visits"] > 1

# Missing clinical values
clinical_columns = ["Age", "EDUC", "SES", "MMSE", "CDR"]
missing = df[clinical_columns].isnull().sum()

summary.to_csv(
    os.path.join(base, "OASIS_longitudinal_inventory.csv"),
    index=False
)

missing.to_csv(
    os.path.join(base, "OASIS_missing_clinical_values.csv"),
    header=["Missing Records"]
)

print("TOTAL PATIENTS:", len(summary))
print("TOTAL MRI RECORDS:", len(df))
print("PATIENTS WITH MULTIPLE VISITS:",
      summary["Multiple_Visits"].sum())

print("\nMISSING CLINICAL VALUES:")
print(missing)

print("\nLongitudinal inventory saved successfully!")
