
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

df = df.sort_values(["Subject ID", "MR Delay"])

df["Visit_Interval_Days"] = df.groupby("Subject ID")["MR Delay"].diff()

intervals = df.dropna(subset=["Visit_Interval_Days"])

print("TOTAL PATIENTS:", df["Subject ID"].nunique())
print("PATIENTS WITH MULTIPLE VISITS:",
      intervals["Subject ID"].nunique())
print("TOTAL VISIT INTERVALS:", len(intervals))

print("\nVISIT INTERVAL STATISTICS:")
print(intervals["Visit_Interval_Days"].describe())

summary = intervals.groupby("Subject ID").agg(
    Total_Intervals=("Visit_Interval_Days", "count"),
    Average_Interval_Days=("Visit_Interval_Days", "mean"),
    Minimum_Interval_Days=("Visit_Interval_Days", "min"),
    Maximum_Interval_Days=("Visit_Interval_Days", "max")
).reset_index()

print("\nPATIENT-WISE VISIT INTERVALS:")
print(summary.to_string(index=False))

output = os.path.join(base, "OASIS_visit_interval_analysis.csv")
summary.to_csv(output, index=False)

print("\nVisit interval report saved successfully!")
