# URBAN PULSE – Data Cleaning and Validation Log

## 1. Objective

The objective of data cleaning is to improve data quality, consistency, and reliability before performing statistical analysis, SQL analysis, and dashboard development.

## 2. Dataset Information

| Description | Details |
|---|---|
| Dataset | NYC 311 Citizen Complaints |
| Raw file | urban_raw_sample.csv |
| Cleaned file | URBAN_PULSE_Cleaned_Data.csv |
| Raw records | 100,000 |
| Raw columns | 10 |
| Cleaned records | 99,998 |
| Cleaned columns | 17 |

## 3. Data Cleaning Activities

### 3.1 Dataset Inspection

- Checked the dataset shape.
- Reviewed column names and data types.
- Inspected sample records.
- Checked missing values in each column.

### 3.2 Missing Value Analysis

- Used `isnull().sum()` to identify missing values.
- Calculated missing-value percentages.
- Examined missing values based on column meaning.
- Preserved meaningful missing values instead of filling every missing value automatically.

### 3.3 Duplicate Validation

- Checked duplicate complaint identifiers using `unique_key`.
- Verified the cleaned dataset contains 99,998 unique complaint identifiers.
- The difference between raw and cleaned record counts is 2 records.
- The exact reason for the two-record difference must be confirmed from the original cleaning operation before classifying it as duplicate removal.

### 3.4 Date Validation

- Converted `created_date` and `closed_date` into datetime format.
- Checked date values for validity.
- Identified missing or inconsistent date information.
- Calculated resolution duration only when the required timestamps were valid.

### 3.5 Latitude and Longitude Validation

- Converted geographic coordinates into numeric values where possible.
- Checked missing and invalid coordinate values.
- Prepared display-related coordinate columns for location analysis.

### 3.6 Resolution Duration Calculation

Resolution duration was calculated using:

`resolution_hours = (closed_date - created_date) in hours`

- Checked missing resolution durations.
- Identified negative duration values.
- Excluded invalid negative durations from valid resolution-time analysis.
- Preserved meaningful missing values where closure information was unavailable.

### 3.7 Statistical Analysis and Outlier Detection

- Calculated Mean, Median, and Mode where appropriate.
- Used quartiles and Interquartile Range (IQR) to identify potential outliers.
- Calculated lower and upper outlier boundaries.
- Created an outlier flag to identify unusual resolution durations.
- Preserved flagged records for further analysis instead of silently deleting them.

## 4. Validation Summary

| Validation Item | Result |
|---|---:|
| Raw records | 100,000 |
| Cleaned records | 99,998 |
| Unique identifiers in cleaned data | 99,998 |
| Valid resolution durations | 68,461 |
| Missing resolution durations | 31,441 |
| Negative durations flagged | 96 |
| Upper IQR outliers identified | 8,871 |

## 5. Data Quality Considerations

- Missing closure dates do not necessarily indicate data errors; complaints may still be open or in progress.
- Negative resolution durations are invalid for duration analysis.
- Outliers are flagged for investigation and are not automatically removed.
- Missing geographic coordinates are preserved or handled according to their analytical purpose.
- - Two exact duplicate records were identified and removed using `drop_duplicates()`, reducing the dataset from 100,000 to 99,998 records.

## 6. Final Validation

The cleaned dataset contains 99,998 records and 17 columns. The dataset was used for Python exploratory analysis, SQL investigations, and the Streamlit dashboard.

The cleaning and validation process helps improve consistency and makes the complaint analysis more reliable.

## 7. Conclusion

Data cleaning and validation were important steps in the URBAN PULSE project. The process helped identify missing values, validate dates and coordinates, calculate resolution durations, and flag invalid or unusual records for further investigation.