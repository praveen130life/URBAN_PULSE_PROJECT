# URBAN PULSE
## Citizen Complaint Intelligence & Resolution Analytics

## 1. Executive Summary

URBAN PULSE is a data analytics project developed to understand NYC 311 citizen complaints, analyze complaint distribution, evaluate department workload, and study complaint resolution duration.

The project uses Python for data cleaning and exploratory data analysis, TiDB Cloud for relational database storage and SQL analysis, and Streamlit for interactive dashboard development.

The main objective is to understand how many complaints are received, where complaints are concentrated, which agencies handle the highest workload, and how long complaints take to resolve.

## 2. Project Objectives

1. Collect and inspect citizen complaint data.
2. Clean and validate the dataset.
3. Identify missing values, duplicates, and invalid records.
4. Calculate complaint resolution duration.
5. Analyze complaint patterns using Python.
6. Store cleaned records in a relational database.
7. Perform SQL-based complaint investigations.
8. Develop an interactive dashboard.
9. Identify useful patterns and insights from the data.

## 3. Project Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Google Colab | Python development environment |
| TiDB Cloud | Relational database |
| SQL | Database queries and analysis |
| Streamlit | Interactive dashboard |
| Plotly | Interactive charts |

## 4. Data Collection

The project uses NYC 311 citizen complaint records.

The raw dataset was collected and saved as a CSV file.

**Raw dataset:** `urban_raw_sample.csv`

| Description | Result |
|---|---:|
| Raw records | 100,000 |
| Raw columns | 10 |

The raw dataset included complaint identifiers, creation dates, agencies, complaint types, descriptions, boroughs, status, geographic coordinates, and closure dates.

## 5. Data Cleaning and Validation

The raw dataset was inspected and cleaned using Python and Pandas.

Major activities included:

- Checking dataset shape and column names.
- Inspecting data types.
- Identifying missing values.
- Checking duplicate complaint identifiers.
- Converting date columns into datetime format.
- Validating latitude and longitude.
- Calculating resolution duration in hours.
- Flagging invalid negative durations.
- Detecting potential outliers using the IQR method.
- Creating additional data-quality and analysis columns.

**Cleaned dataset:** `URBAN_PULSE_Cleaned_Data.csv`

| Description | Result |
|---|---:|
| Cleaned records | 99,998 |
| Cleaned columns | 17 |
| Unique identifiers | 99,998 |
| Valid resolution durations | 68,461 |
| Missing resolution durations | 31,441 |
| Negative durations flagged | 96 |
| Upper IQR outliers | 8,871 |

The two-record difference between raw and cleaned datasets should be explained using the original cleaning operation and validation log.

## 6. Feature Engineering

Additional columns were prepared to support analysis.

These included:

- `resolution_hours`
- `date_quality_flag`
- `latitude_display`
- `longitude_display`
- `closure_status`
- `duration_quality`
- `outlier_flag`

Resolution duration was calculated from valid creation and closure timestamps.

Invalid negative durations were flagged and excluded from valid duration analysis.

## 7. Exploratory Data Analysis (EDA)

Python was used to understand the cleaned dataset.

The analysis included:

- Dataset inspection.
- Missing-value analysis.
- Descriptive statistics.
- Mean, Median, and Mode.
- Resolution duration distribution.
- Outlier detection using IQR.
- Complaint type distribution.
- Borough-wise complaint analysis.
- Agency workload analysis.
- Weekday and hourly complaint patterns.

### 7.1 Resolution Duration Statistics

| Measure | Result |
|---|---:|
| Mean | 17.73 hours |
| Median | 2.70 hours |
| Mode | 0 hours |
| Standard Deviation | 29.94 hours |
| Q1 | 0.76 hours |
| Q3 | 21.51 hours |

The mean being higher than the median indicates a right-skewed resolution-duration distribution.

### 7.2 Outlier Analysis

The Interquartile Range method was used.

IQR = Q3 - Q1

Upper Bound = Q3 + (1.5 × IQR)

The calculated upper IQR boundary was approximately 52.64 hours. A total of 8,871 upper outliers were flagged for investigation.

### 7.3 Borough Analysis

| Borough | Complaints |
|---|---:|
| Brooklyn | 30,620 |
| Queens | 22,773 |
| Manhattan | 22,349 |
| Bronx | 20,686 |
| Staten Island | 3,448 |
| Unspecified | 122 |

Brooklyn recorded the highest complaint volume.

### 7.4 Complaint Type Analysis

Major complaint categories included:

- Illegal Parking – 17,064
- Heat/Hot Water – 12,515
- Noise – Residential – 9,479
- Blocked Driveway – 4,932
- Unsanitary Condition – 4,028

Illegal Parking recorded the highest complaint volume.

### 7.5 Agency Analysis

| Agency | Complaints |
|---|---:|
| NYPD | 41,552 |
| HPD | 28,726 |
| DSNY | 7,329 |
| DOT | 6,092 |
| DEP | 4,796 |

NYPD recorded the highest workload in the dataset.

## 8. SQL Database Implementation

TiDB Cloud was used as the MySQL-compatible relational database.

**Database:** `urban_pulse_db`

**Main table:** `service_requests`

The cleaned CSV dataset was loaded into the database.

SQL analysis covered filtering, grouping, aggregation, sorting, date-based analysis, complaint distribution, agency workload, borough analysis, and resolution performance.

The SQL analysis complemented the Python EDA.

### Key SQL Analysis Findings

### Task 14 – Agency-wise Recorded Closure Rate

The agency-wise closure rate was calculated using records where `status = 'Closed'` to maintain consistency with the Streamlit dashboard KPI.

- NYPD recorded a closure rate of 98.31%.
- DHS recorded 93.48%.
- DSNY recorded 77.95%.
- DEP recorded 53.52%.
- DOT recorded 50.49%.

### Task 15 – High Complaint Volume and Long Median Resolution

Complaint categories were compared using total request volume and median valid resolution duration. Categories with at least 100 valid resolution records were included.

- Illegal Parking had the highest complaint volume, with 17,064 requests.
- Heat/Hot Water recorded 12,515 requests and a median resolution time of approximately 61.39 hours.
- Unsanitary Condition recorded 4,028 requests and a median resolution time of approximately 68.13 hours.

These findings identify differences in complaint volume and resolution duration. They do not establish the reasons for those differences.
## 9. Streamlit Dashboard Development

An interactive dashboard was developed using Streamlit.

The dashboard reads the cleaned CSV dataset.

### Dashboard Navigation

1. Overview
2. Complaint Analysis
3. Agency Analysis
4. Borough Analysis

### Interactive Filters

- Date Range
- Borough
- Complaint Type

### Key Performance Indicators

1. Total Requests – distinct complaint identifiers.
2. Recorded Closure – percentage of records with Closed status.
3. Open Requests – records without Closed
4. Median Resolution – median of valid resolution durations in hours.
5. Over 72 Hours – percentage of valid resolution durations exceeding 72 hours.

All five KPIs are recalculated based on the selected dashboard filters.

### Dashboard Visualizations

The dashboard includes five visualizations:

1. Complaint Type Distribution – top 10 complaint categories.
2. Borough-wise Complaint Distribution – complaint volume by borough.
3. Agency Workload – top 10 agencies by complaint volume.
4. Resolution Time Distribution – distribution of valid resolution durations.
5. Weekday and Hour Complaint Heatmap – complaint activity by weekday and hour.

### Filter Testing and Validation

The dashboard was tested using different date ranges, borough selections, and complaint types.

- Bronx filter: 20,686 requests.
- Bronx and Illegal Parking filters: 2,605 requests.
- December 4–6, 2026: 30,681 requests.
- No matching records: zero KPI values displayed without application failure.

### Conclusion

The URBAN PULSE project combines data extraction, cleaning, validation, Python exploratory data analysis, statistical investigation, SQL analysis, and an interactive Streamlit dashboard.

The analysis provides insights into complaint volume, agency workload, borough distribution, and resolution duration. The results support data-driven investigation of citizen service requests.