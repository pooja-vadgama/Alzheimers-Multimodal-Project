
import os
import pandas as pd

base = r"G:\pooja\Alzheimer_Project\Week_01_Dataset\OASIS_2"

excel = os.path.join(base, "oasis_longitudinal_demographics-8d83e569fa2e2d30.xlsx")

df = pd.read_excel(excel)

folders = set()

for root, dirs, files in os.walk(base):
    for folder in dirs:
        folders.add(folder)

df["MRI ID"] = df["MRI ID"].astype(str).str.strip()

df["Matched"] = df["MRI ID"].isin(folders)

print("\nTOTAL MRI RECORDS:", len(df))
print("UNIQUE SUBJECTS:", df["Subject ID"].nunique())
print("MATCHED MRI FOLDERS:", df["Matched"].sum())
print("MISSING MRI FOLDERS:", (~df["Matched"]).sum())
print("\nGROUP COUNTS:")
print(df["Group"].value_counts())

visits = df.groupby("Subject ID").size()
print("\nSUBJECTS WITH MULTIPLE VISITS:", (visits > 1).sum())

df.to_csv(os.path.join(base, "OASIS_matching_report.csv"), index=False)

print("\nReport saved successfully!")
