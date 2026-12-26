
import os
import pandas as pd

base = r"G:\pooja\Alzheimer_Project\Week_01_Dataset\OASIS_2"

excel = os.path.join(
    base,
    "oasis_longitudinal_demographics-8d83e569fa2e2d30.xlsx"
)

df = pd.read_excel(excel)

# Keep patient and clinical information
columns = [
    "Subject ID", "MRI ID", "Group", "Visit",
    "MR Delay", "Age", "EDUC", "SES", "MMSE", "CDR"
]

report = df[columns].copy()

# Check missing patient and MRI IDs
report["Linkage Status"] = report.apply(
    lambda row: "Linked"
    if pd.notna(row["Subject ID"]) and pd.notna(row["MRI ID"])
    else "Missing ID",
    axis=1
)

print("TOTAL RECORDS:", len(report))
print("LINKED RECORDS:",
      (report["Linkage Status"] == "Linked").sum())
print("MISSING ID RECORDS:",
      (report["Linkage Status"] == "Missing ID").sum())

report.to_csv(
    os.path.join(base, "OASIS_clinical_MRI_linkage.csv"),
    index=False
)

print("\nClinical-MRI linkage report saved!")
