
import pandas as pd
from sklearn.impute import SimpleImputer

train = pd.read_csv("train.csv")
validation = pd.read_csv("validation.csv")
test = pd.read_csv("test.csv")

columns = ["SES", "MMSE"]

# Fit imputer only on training data
imputer = SimpleImputer(strategy="median")

train[columns] = imputer.fit_transform(train[columns])

# Use the same training medians for validation and test
validation[columns] = imputer.transform(validation[columns])
test[columns] = imputer.transform(test[columns])

print("TRAINING MEDIANS:")
for col, value in zip(columns, imputer.statistics_):
    print(col, ":", value)

print("\nMISSING VALUES AFTER IMPUTATION:")
print("Train:", train[columns].isnull().sum().sum())
print("Validation:", validation[columns].isnull().sum().sum())
print("Test:", test[columns].isnull().sum().sum())

# Save processed datasets
train.to_csv("train_imputed.csv", index=False)
validation.to_csv("validation_imputed.csv", index=False)
test.to_csv("test_imputed.csv", index=False)

print("\nTraining-only imputation completed.")
