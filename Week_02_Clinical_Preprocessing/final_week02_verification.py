
import pandas as pd

train = pd.read_csv("train_imputed.csv")
validation = pd.read_csv("validation_imputed.csv")
test = pd.read_csv("test_imputed.csv")

all_data = pd.concat([train, validation, test])

train_ids = set(train["Subject ID"])
val_ids = set(validation["Subject ID"])
test_ids = set(test["Subject ID"])

print("TOTAL RECORDS:", len(all_data))
print("TOTAL PATIENTS:", all_data["Subject ID"].nunique())
print("UNIQUE MRI IDS:", all_data["MRI ID"].nunique())

print("\nPATIENT OVERLAP:")
print("Train-Validation:", len(train_ids & val_ids))
print("Train-Test:", len(train_ids & test_ids))
print("Validation-Test:", len(val_ids & test_ids))

print("\nMISSING VALUES:")
print(all_data[["SES", "MMSE"]].isnull().sum())

print("\nDUPLICATE MRI IDS:", all_data["MRI ID"].duplicated().sum())

print("\nSPLIT RECORD COUNTS:")
print("Train:", len(train))
print("Validation:", len(validation))
print("Test:", len(test))
