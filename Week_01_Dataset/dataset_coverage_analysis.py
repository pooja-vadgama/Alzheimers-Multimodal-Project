import pandas as pd
import os

# Dataset folder path
base = input("Enter OASIS_2 dataset folder path: ").strip().strip('"')

# Find Excel file
excel_file = None

for file in os.listdir(base):
    if file.endswith(".xlsx"):
        excel_file = os.path.join(base, file)
        break

if excel_file is None:
    print("Excel file not found!")
    exit()

# Read dataset
df = pd.read_excel(excel_file)

# Patient-wise visit count
patient_visits = df.groupby("Subject ID").agg(
    Total_Visits=("MRI ID", "count"),
    Group=("Group", "first")
).reset_index()

# Visit distribution
visit_distribution = patient_visits["Total_Visits"].value_counts().sort_index()

# Patient group count
group_counts = patient_visits["Group"].value_counts()

print("\nDATASET COVERAGE ANALYSIS")

print("\nTOTAL PATIENTS:", len(patient_visits))
print("TOTAL MRI RECORDS:", len(df))

print("\nPATIENT VISIT DISTRIBUTION:")
print(visit_distribution)

print("\nPATIENT GROUP COUNTS:")
print(group_counts)

print("\nPATIENTS WITH 2 OR MORE VISITS:",
      (patient_visits["Total_Visits"] >= 2).sum())

print("\nPATIENTS WITH 3 OR MORE VISITS:",
      (patient_visits["Total_Visits"] >= 3).sum())

# Save reports
patient_visits.to_csv(
    os.path.join(base, "OASIS_patient_visit_coverage.csv"),
    index=False
)

visit_distribution.to_csv(
    os.path.join(base, "OASIS_visit_distribution.csv")
)

print("\nReports saved successfully!")