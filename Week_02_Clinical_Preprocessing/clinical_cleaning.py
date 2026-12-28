
import pandas as pd

file_path = r"G:\pooja\Alzheimer_Project\Week_01_Dataset\OASIS_2\oasis_longitudinal_demographics-8d83e569fa2e2d30.xlsx"

df = pd.read_excel(file_path)

# Clean column names
df.columns = df.columns.str.strip()

# Clean categorical values
for col in ["Group", "M/F", "Hand"]:
    df[col] = df[col].astype("string").str.strip()

df["Group"] = df["Group"].replace({
    "nondemented": "Nondemented",
    "demented": "Demented",
    "converted": "Converted"
})

df["M/F"] = df["M/F"].str.upper()
df["Hand"] = df["Hand"].str.upper()

# Validate clinical ranges
checks = {
    "Age": df["Age"].between(60, 100),
    "EDUC": df["EDUC"].between(0, 30),
    "SES": df["SES"].between(1, 5),
    "MMSE": df["MMSE"].between(0, 30),
    "CDR": df["CDR"].isin([0, 0.5, 1, 2]),
    "MR Delay": df["MR Delay"] >= 0,
    "nWBV": df["nWBV"].between(0, 1)
}

print("VALIDATION RESULTS:")
for col, result in checks.items():
    print(col, "Invalid rows:", (~result).sum())

# Save cleaned copy without filling missing values
output_path = "clinical_cleaned.csv"
df.to_csv(output_path, index=False)

print("\nCleaned dataset saved:", output_path)
print("Dataset shape:", df.shape)
print("Missing values:")
print(df.isnull().sum())
