# URBAN PULSE – SQL Database Documentation

## 1. Objective

The objective of SQL implementation is to store the cleaned citizen complaint dataset in a relational database and perform structured queries for complaint analysis and reporting.

## 2. Database Information

| Item | Details |
|---|---|
| Database Platform | TiDB Cloud |
| Database Name | urban_pulse_db |
| Main Table | service_requests |
| Database Compatibility | MySQL-compatible |
| Records Loaded | 99,998 |
| Source File | URBAN_PULSE_Cleaned_Data.csv |

## 3. Database and Table Setup

The database `urban_pulse_db` was created in TiDB Cloud.

The main table `service_requests` was prepared to store the cleaned citizen complaint records.

The table structure was designed to hold complaint identifiers, dates, agency information, complaint categories, location details, status, resolution duration, and data-quality fields.

## 4. Data Loading Process

The cleaned CSV dataset was used as the source for database loading.

The following steps were followed:

1. Connected to the TiDB Cloud database.
2. Selected the `urban_pulse_db` database.
3. Prepared the `service_requests` table.
4. Loaded the cleaned CSV records into the table.
5. Performed record-count validation.
6. Verified that 99,998 records were loaded.

## 5. SQL Analysis Activities

SQL was used to perform structured analysis of the complaint dataset.

The analysis included:

### 5.1 Filtering

- Retrieved complaints based on selected conditions.
- Filtered records by borough, agency, complaint type, and status.

### 5.2 Grouping and Aggregation

- Counted complaints by complaint type.
- Analyzed borough-wise complaint distribution.
- Calculated agency-wise workload.
- Summarized complaint status distribution.

### 5.3 Sorting and Ranking

- Identified complaint categories with higher request volumes.
- Sorted agencies and boroughs based on complaint counts.

### 5.4 Date-Based Analysis

- Analyzed complaint creation dates.
- Examined complaint trends over time.
- Used date-related functions for time-based grouping.

### 5.5 Resolution Analysis

- Analyzed valid resolution durations.
- Calculated average and other summary statistics where appropriate.
- Identified complaints requiring longer resolution times.

## 6. Database Validation

The following checks were performed:

- Verified database and table availability.
- Checked the loaded record count.
- Reviewed table columns.
- Validated the loaded data using SQL queries.
- Compared SQL analysis results with Python analysis where applicable.

## 7. SQL and Python Integration in the Project

SQL and Python were used for different analytical purposes.

| SQL | Python |
|---|---|
| Database storage and querying | Data cleaning and preparation |
| Filtering and grouping | Statistical analysis |
| Aggregation and sorting | Exploratory Data Analysis |
| Database-based analysis | Visualization and feature engineering |

## 8. Conclusion

TiDB Cloud was used as the MySQL-compatible relational database for the URBAN PULSE project.

The cleaned complaint dataset was loaded into the `service_requests` table, and SQL queries were used to investigate complaint patterns, department workload, borough distribution, status, and resolution performance.

The SQL analysis complemented the Python analysis and supported the overall complaint intelligence dashboard.