# Week 01 – Dataset Collection and Inventory

## Project Title
**Explainable Multimodal Deep Learning for Early Prediction of Alzheimer's Disease**

## 1. Overview
Week 01 focuses on collecting, inspecting, and analyzing the OASIS-2 dataset for Alzheimer's disease research.

The main objective is to examine clinical records, MRI data, patient identifiers, and longitudinal information before selecting suitable prediction tasks.

## 2. Dataset Information
- Dataset: OASIS-2
- Total Patients: 150
- Total Clinical/MRI Records: 373
- Unique MRI IDs: 373
- MRI Format: Analyze format (`.hdr` and `.img`)

## 3. Tasks Completed

- OASIS-2 dataset inspection
- MRI file pair verification
- MRI readability testing
- Patient-wise longitudinal inventory
- Clinical-MRI identifier linkage
- Converted patient analysis
- CDR score transition analysis
- Visit interval analysis
- Dataset coverage analysis
- Final dataset summary generation

## 4. Dataset Analysis Results

### Patient Group Distribution

| Group | Patients |
|---|---:|
| Nondemented | 72 |
| Demented | 64 |
| Converted | 14 |
| **Total** | **150** |

### Visit Coverage

| Visit Count | Patients |
|---|---:|
| 2 Visits | 94 |
| 3 Visits | 43 |
| 4 Visits | 9 |
| 5 Visits | 4 |
| **Total** | **150** |

- Patients with 2 or more visits: 150
- Patients with 3 or more visits: 56

### MRI Verification

- Total MRI folders: 373
- Complete HDR/IMG pairs: 1,368
- Successful MRI readability checks: 1,368
- Failed MRI readability checks: 0

### Clinical Data Missing Values

| Clinical Feature | Missing Values |
|---|---:|
| Age | 0 |
| EDUC | 0 |
| SES | 19 |
| MMSE | 2 |
| CDR | 0 |

### Longitudinal Analysis

- Total visit intervals: 223
- Average visit interval: 718.75 days
- Median visit interval: 673 days
- Converted patients: 14
- Converted group MRI records: 37

The CDR analysis compares the first and last observed CDR scores for each patient in the Converted group. These score changes are observations and should not be interpreted as independently confirmed diagnosis transitions.

## 5. Python Scripts

The following scripts were developed for dataset inspection and analysis:

- `check_oasis.py`
- `check_nifti.py`
- `test_mri.py`
- `check_all_mri.py`
- `patient_inventory.py`
- `clinical_mri_linkage.py`
- `converted_analysis.py`
- `visit_interval_analysis.py`
- `dataset_coverage_analysis.py`
- `final_dataset_summary.py`

## 6. Generated Reports

The analysis scripts generate CSV and TXT reports containing patient-level inventory, MRI verification, linkage,

## 7. Data Visualizations

The following charts summarize the OASIS-2 dataset analysis.

### Patient Group Distribution
![Patient Group Distribution](visualizations/patient_group_distribution.png)

### Visit Distribution
![Visit Distribution](visualizations/visit_distribution.png)

### Visit Interval Distribution
![Visit Interval Distribution](visualizations/visit_interval_distribution.png)

### Missing Clinical Values
![Missing Clinical Values](visualizations/missing_clinical_values.png)

### Week 02 - Clinical Data Preprocessing

[View Week 02 Documentation](Week_02_Clinical_Preprocessing/README.md)
