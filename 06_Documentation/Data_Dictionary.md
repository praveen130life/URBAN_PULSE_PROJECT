# URBAN PULSE – Data Dictionary

## 1. Project Overview

**Project Title:** Citizen Complaint Intelligence & Resolution Analytics

**Purpose:** To analyze citizen complaints, understand complaint distribution, measure resolution duration, and identify complaint patterns across boroughs, agencies, weekdays, and hours.

**Dataset:** NYC 311 Citizen Complaint Records

**Raw Dataset:** 100,000 records and 10 columns.

**Cleaned Dataset:** 99,998 records and 17 columns.

## 2. Dataset Description

The cleaned dataset contains original complaint information along with additional columns created during data cleaning, validation, and feature engineering.

## 3. Column Definitions

| No. | Column Name | Data Type | Description | Purpose |
|---:|---|---|---|---|
| 1 | unique_key | Integer / ID | Unique identifier for each complaint | Identify individual complaints |
| 2 | created_date | Datetime | Date and time when complaint was created | Time-based analysis |
| 3 | agency | Categorical | Department responsible for handling complaint | Agency workload analysis |
| 4 | complaint_type | Categorical | Main category of the complaint | Complaint distribution analysis |
| 5 | descriptor | Categorical / Text | Detailed description of complaint | Understand complaint details |
| 6 | borough | Categorical | Geographic borough associated with complaint | Borough-wise analysis |
| 7 | status | Categorical | Current recorded complaint status | Closure and open request analysis |
| 8 | latitude | Float | Geographic latitude coordinate | Location analysis |
| 9 | longitude | Float | Geographic longitude coordinate | Location analysis |
| 10 | closed_date | Datetime | Date and time when complaint was closed | Closure tracking |
| 11 | resolution_hours | Float | Time taken to resolve a complaint, in hours | Resolution-time analysis |
| 12 | date_quality_flag | Categorical | Indicates date-data quality or validation status | Identify date-quality issues |
| 13 | latitude_display | Text / Numeric | Prepared latitude value for display | Map and location presentation |
| 14 | longitude_display | Text / Numeric | Prepared longitude value for display | Map and location presentation |
| 15 | closure_status | Categorical | Derived classification of complaint closure | Closure analysis |
| 16 | duration_quality | Categorical | Indicates whether resolution duration is valid | Valid-duration analysis |
| 17 | outlier_flag | Categorical / Boolean | Indicates whether resolution duration is flagged as an outlier | Outlier analysis |

## 4. Data Cleaning and Transformation

The following transformations were performed:

1. Checked missing values in dataset columns.
2. Checked duplicate complaint identifiers.
3. Converted date columns into appropriate datetime format.
4. Validated creation and closure dates.
5. Converted latitude and longitude into numeric values where possible.
6. Calculated resolution duration in hours using valid creation and closure timestamps.
7. Identified negative and invalid resolution durations.
8. Used statistical methods such as Mean, Median, Mode, and IQR where appropriate.
9. Created additional quality and analysis columns.

## 5. Dataset Summary

| Description | Count |
|---|---:|
| Raw records | 100,000 |
| Cleaned records | 99,998 |
| Raw columns | 10 |
| Cleaned columns | 17 |
| Unique complaint identifiers in cleaned data | 99,998 |
| Valid resolution durations | 68,461 |
| Missing resolution durations | 31,441 |
| Negative durations flagged | 96 |

**Note:** The difference between raw and cleaned record counts must be explained using the final cleaning validation log. Negative durations are flagged as invalid and are not included in valid resolution-time analysis.

## 6. Conclusion

The Data Dictionary describes the structure, meaning, and analytical purpose of all 17 columns in the cleaned URBAN PULSE dataset. It provides a reference for understanding the data used in Python analysis, SQL queries, and the Streamlit dashboard.