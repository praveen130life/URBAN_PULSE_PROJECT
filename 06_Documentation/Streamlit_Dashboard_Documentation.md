# URBAN PULSE – Streamlit Dashboard Documentation

## 1. Introduction

The URBAN PULSE Streamlit dashboard was developed to provide an interactive interface for analyzing NYC 311 citizen complaints.

The dashboard helps users explore complaint distribution, department workload, borough-wise patterns, and resolution performance.

## 2. Technology Used

- Python
- Streamlit
- Pandas
- Plotly
- Matplotlib
- CSV dataset

## 3. Data Source

The dashboard uses the cleaned CSV file:

`data/URBAN_PULSE_Cleaned_Data.csv`

Dataset details:

- 99,998 records
- 17 columns
- Cleaned citizen complaint data

## 4. Dashboard Navigation

The dashboard contains four navigation sections:

1. Overview
2. Complaint Analysis
3. Agency Analysis
4. Borough Analysis

## 5. Interactive Filters

Three filters are available:

### Date Range Filter
Allows users to select the complaint creation date range.

### Borough Filter
Allows users to filter complaints by borough.

### Complaint Type Filter
Allows users to select specific complaint categories.

The filters work together and update the displayed KPIs, summaries, and visualizations.

## 6. Key Performance Indicators (KPIs)

The Overview page displays five important performance indicators.

| KPI | Description |
|---|---|
| Total Requests | Number of unique complaint records |
| Recorded Closure | Percentage of complaints with Closed status |
| Open Requests | Complaints not having Closed status |
| Median Resolution | Median of valid resolution durations in hours |
| Over 72 Hours | Percentage of valid resolution durations exceeding 72 hours |

All five KPIs are recalculated based on the selected filters.

## 7. Dashboard Visualizations

Five visualizations were developed.

### 7.1 Complaint Type Distribution

Displays the top 10 complaint categories based on complaint volume.

### 7.2 Borough-wise Complaint Distribution

Displays the number of complaints recorded in each borough.

### 7.3 Agency Workload

Displays the top 10 agencies based on complaint volume.

### 7.4 Resolution Time Distribution

Groups valid resolution durations into time intervals:

- 0–1 hour
- 1–6 hours
- 6–12 hours
- 12–24 hours
- 24–48 hours
- 48–72 hours
- Above 72 hours

### 7.5 Weekday and Hour Complaint Heatmap

Displays complaint counts by weekday and hour of creation.

- X-axis: Hour of day (0–23)
- Y-axis: Monday to Sunday
- Cell colour: Complaint volume

This visualization helps identify periods with relatively higher complaint activity.

## 8. Filter Testing and Validation

The dashboard filters and KPI calculations were tested using different selections.

### Test 1 – Bronx Filter

| KPI | Result |
|---|---:|
| Total Requests | 20,686 |
| Recorded Closure | 58.90% |
| Open Requests | 8,502 |
| Median Resolution | 3.98 hours |
| Over 72 Hours | 7.31% |

### Test 2 – Bronx and Illegal Parking

| KPI | Result |
|---|---:|
| Total Requests | 2,605 |
| Recorded Closure | 98.89% |
| Open Requests | 29 |
| Median Resolution | 1.80 hours |
| Over 72 Hours | 0.00% |

### Test 3 – Date Range: December 4–6, 2026

| KPI | Result |
|---|---:|
| Total Requests | 30,681 |
| Recorded Closure | 78.85% |
| Open Requests | 6,489 |
| Median Resolution | 3.21 hours |
| Over 72 Hours | 15.18% |

### Test 4 – No Matching Records

The dashboard was tested with a combination of filters that returned no matching records.

The dashboard displayed zero KPI values without crashing. The no-records message was also designed to handle empty results.

## 9. Error Handling

The application includes handling for:

- Missing CSV file.
- Required columns not available.
- Data loading errors.
- Empty filter results.
- Missing valid resolution-duration data.

## 10. Conclusion

The Streamlit dashboard provides an interactive way to explore citizen complaint data.

It combines filters, KPI calculations, tables, and visualizations to support complaint monitoring and resolution analytics.

The dashboard uses the cleaned CSV dataset as its data source, while SQL database analysis is maintained separately in TiDB Cloud.