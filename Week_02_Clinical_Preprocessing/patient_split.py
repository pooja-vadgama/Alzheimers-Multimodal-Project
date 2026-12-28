
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

df = pd.read_csv("clinical_cleaned.csv")

# Split patients into 80% training and 20% test
split1 = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_index, test_index = next(
    split1.split(df, groups=df["Subject ID"])
)

train = df.iloc[train_index].copy()
test = df.iloc[test_index].copy()

# Split training patients into train and validation
split2 = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_index, val_index = next(
    split2.split(train, groups=train["Subject ID"])
)

validation = train.iloc[val_index].copy()
train = train.iloc[train_index].copy()

# Verify patient isolation
train_ids = set(train["Subject ID"])
val_ids = set(validation["Subject ID"])
test_ids = set(test["Subject ID"])

print("TRAIN PATIENTS:", len(train_ids))
print("VALIDATION PATIENTS:", len(val_ids))
print("TEST PATIENTS:", len(test_ids))

print("\nOVERLAPPING PATIENTS:")
print("Train-Validation:", len(train_ids & val_ids))
print("Train-Test:", len(train_ids & test_ids))
print("Validation-Test:", len(val_ids & test_ids))

# Save local split files
train.to_csv("train.csv", index=False)
validation.to_csv("validation.csv", index=False)
test.to_csv("test.csv", index=False)

print("\nPatient-wise split completed.")
