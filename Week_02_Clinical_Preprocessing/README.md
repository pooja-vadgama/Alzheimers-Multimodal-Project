
# Week 02 — Clinical Data Preprocessing

## Objective
Clean clinical variables, handle missing values, and create patient-disjoint training, validation, and testing partitions.

## 1. Dataset Overview
- Total patients: 150
- Total clinical/MRI records: 373
- Unique MRI IDs: 373
- Dataset: OASIS-2

## 2. Clinical Data Cleaning
- Checked clinical variable data types.
- Cleaned categorical values.
- Validated Age, EDUC, SES, MMSE, CDR, MR Delay, and nWBV.
- Checked duplicate MRI IDs.
- No invalid values were found apart from missing SES and MMSE values.

## 3. Missing Value Analysis

| Variable | Missing Values |
|---|---:|
| SES | 19 |
| MMSE | 2 |

## 4. Missing Value Imputation
Median imputation was applied.

The imputer was fitted only on the training dataset. The same training medians were applied to validation and testing datasets.

| Variable | Training Median |
|---|---:|
| SES | 2.0 |
| MMSE | 29.0 |

After imputation, no missing values remained in these variables.

## 5. Patient-Disjoint Data Splitting

The GroupShuffleSplit method was used to ensure that all visits belonging to one patient remained in the same partition.

| Dataset | Patients | Records |
|---|---:|---:|
| Training | 96 | 242 |
| Validation | 24 | 55 |
| Testing | 30 | 76 |
| Total | 150 | 373 |

## 6. Split Isolation Verification

| Verification | Result |
|---|---:|
| Train-Validation overlap | 0 |
| Train-Test overlap | 0 |
| Validation-Test overlap | 0 |
| Duplicate MRI IDs | 0 |

No patient overlap was found between the three partitions.

## 7. Final Outcome

- Clinical variables were inspected and cleaned.
- Missing SES and MMSE values were handled using training-only median imputation.
- Patient-disjoint partitions were successfully created.
- All 373 records and 150 patients were preserved.
- Split isolation and duplicate MRI ID checks passed.

## 8. Python Scripts

- `clinical_data_check.py`
- `clinical_cleaning.py`
- `patient_split.py`
- `handle_missing_values.py`
- `final_week02_verification.py`

## Privacy Note

Raw MRI data and patient-level clinical datasets and split CSV files are not included in this public repository.
