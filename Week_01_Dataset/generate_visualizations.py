
import pandas as pd
import matplotlib.pyplot as plt
import os

# Dataset path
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

df = pd.read_excel(excel_file)

# Create output folder
output_folder = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "visualizations"
)
os.makedirs(output_folder, exist_ok=True)

# Patient-wise data
patients = df.groupby("Subject ID").agg(
    Total_Visits=("MRI ID", "count"),
    Group=("Group", "first")
).reset_index()

# 1. Patient Group Distribution
group_counts = patients["Group"].value_counts()

plt.figure(figsize=(8, 5))
group_counts.plot(kind="bar")
plt.title("Patient Group Distribution")
plt.xlabel("Patient Group")
plt.ylabel("Number of Patients")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "patient_group_distribution.png"), dpi=300)
plt.close()

# 2. Visit Distribution
visit_counts = patients["Total_Visits"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
visit_counts.plot(kind="bar")
plt.title("Patient Visit Distribution")
plt.xlabel("Number of Visits")
plt.ylabel("Number of Patients")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "visit_distribution.png"), dpi=300)
plt.close()

# 3. Visit Interval Histogram
sorted_df = df.sort_values(["Subject ID", "MR Delay"])
intervals = sorted_df.groupby("Subject ID")["MR Delay"].diff().dropna()

plt.figure(figsize=(8, 5))
plt.hist(intervals, bins=15)
plt.title("Longitudinal Visit Interval Distribution")
plt.xlabel("Visit Interval (Days)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "visit_interval_distribution.png"), dpi=300)
plt.close()

# 4. Missing Clinical Values
features = ["Age", "EDUC", "SES", "MMSE", "CDR"]
missing_values = df[features].isnull().sum()

plt.figure(figsize=(8, 5))
missing_values.plot(kind="bar")
plt.title("Missing Clinical Values")
plt.xlabel("Clinical Features")
plt.ylabel("Number of Missing Values")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "missing_clinical_values.png"), dpi=300)
plt.close()

print("\nAll 4 charts generated successfully!")
print("Charts saved in:", output_folder)
