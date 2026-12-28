import pandas as pd

file_path = r"G:\pooja\Alzheimer_Project\Week_01_Dataset\OASIS_2\oasis_longitudinal_demographics-8d83e569fa2e2d30.xlsx"

df = pd.read_excel(file_path)

columns = ["SES", "MMSE", "CDR", "EDUC", "Age"]

for col in columns:
    print("\n", col)
    print("Unique Values:", sorted(df[col].dropna().unique()))

print("\nDuplicate MRI IDs:", df["MRI ID"].duplicated().sum())

print("Unique Patients:", df["Subject ID"].nunique())

print("Unique MRI Records:", df["MRI ID"].nunique())