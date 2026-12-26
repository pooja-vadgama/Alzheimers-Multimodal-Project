
import pandas as pd
import os

base = input("Enter OASIS_2 dataset folder path: ").strip().strip('"')

excel_file = None

for file in os.listdir(base):
    if file.endswith(".xlsx"):
        excel_file = os.path.join(base, file)
        break

if excel_file is None:
    print("Excel file not found!")
    exit()

df = pd.read_excel(excel_file)

patients = df.groupby("Subject ID").agg(
    Total_Visits=("MRI ID", "count"),
    Group=("Group", "first")
).reset_index()

print("\n========== OASIS-2 FINAL DATASET SUMMARY ==========")

print("\n1. DATASET OVERVIEW")
print("Total Patients:", df["Subject ID"].nunique())
print("Total Clinical/MRI Records:", len(df))
print("Total Unique MRI IDs:", df["MRI ID"].nunique())

print("\n2. PATIENT GROUP DISTRIBUTION")
print(patients["Group"].value_counts())

print("\n3. VISIT COVERAGE")
print("Patients with 2+ visits:",
      (patients["Total_Visits"] >= 2).sum())
print("Patients with 3+ visits:",
      (patients["Total_Visits"] >= 3).sum())

print("\n4. CLINICAL DATA MISSING VALUES")
print(df[["Age", "EDUC", "SES", "MMSE", "CDR"]].isnull().sum())

print("\n5. LONGITUDINAL INTERVAL")
intervals = df.sort_values(
    ["Subject ID", "MR Delay"]
).groupby("Subject ID")["MR Delay"].diff().dropna()

print("Total Visit Intervals:", len(intervals))
print("Average Interval (Days):", round(intervals.mean(), 2))
print("Median Interval (Days):", round(intervals.median(), 2))

print("\n6. CONVERTED GROUP")
converted = patients[patients["Group"] == "Converted"]
print("Converted Patients:", len(converted))
print("Converted MRI Records:",
      df[df["Group"] == "Converted"].shape[0])

print("\n===================================================")

# Save summary
summary_file = os.path.join(base, "OASIS_final_dataset_summary.txt")

with open(summary_file, "w") as f:
    f.write("OASIS-2 FINAL DATASET SUMMARY\n")
    f.write(f"Total Patients: {df['Subject ID'].nunique()}\n")
    f.write(f"Total Records: {len(df)}\n")
    f.write(f"Unique MRI IDs: {df['MRI ID'].nunique()}\n")
    f.write(f"Patients with 2+ visits: {(patients['Total_Visits'] >= 2).sum()}\n")
    f.write(f"Patients with 3+ visits: {(patients['Total_Visits'] >= 3).sum()}\n")
    f.write(f"Total Visit Intervals: {len(intervals)}\n")
    f.write(f"Average Visit Interval: {intervals.mean():.2f} days\n")
    f.write(f"Median Visit Interval: {intervals.median():.2f} days\n")
    f.write(f"Converted Patients: {len(converted)}\n")

print("\nFinal summary saved:", summary_file)

