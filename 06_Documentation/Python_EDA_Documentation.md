# URBAN PULSE – Python Exploratory Data Analysis (EDA)

## 1. Objective

The objective of Exploratory Data Analysis (EDA) is to understand citizen complaint patterns, identify trends, examine resolution durations, and generate meaningful insights from the cleaned NYC 311 complaint dataset.

## 2. Tools and Libraries

The following tools and Python libraries were used:

- Python
- Google Colab
- Pandas – Data manipulation and analysis
- NumPy – Numerical operations
- Matplotlib – Data visualization
- Seaborn – Statistical visualization, where applicable

## 3. Dataset Inspection

The cleaned dataset was loaded into Pandas for analysis.

The following inspection activities were performed:

- Checked dataset shape.
- Reviewed column names.
- Checked data types.
- Viewed sample records.
- Examined descriptive statistics.
- Checked unique complaint identifiers.

**Dataset summary:**

| Description | Result |
|---|---:|
| Records | 99,998 |
| Columns | 17 |
| Unique identifiers | 99,998 |

## 4. Missing Value Analysis

Missing values were examined using Pandas functions such as:

- `isnull().sum()`
- `isnull().mean() * 100`

The analysis identified missing closure dates and resolution durations.

Missing values were handled according to the meaning of each column. Meaningful missing values, such as unresolved complaint closure dates, were not automatically replaced with statistical values.

## 5. Statistical Analysis

Mean, Median, and Mode were examined to understand the distribution of numerical and categorical data.

### Resolution Duration Statistics

| Statistical Measure | Result |
|---|---:|
| Mean | 17.73 hours |
| Median | 2.70 hours |
| Mode | 0 hours |
| Standard Deviation | 29.94 hours |
| Q1 | 0.76 hours |
| Q3 | 21.51 hours |

The mean is considerably higher than the median, indicating a right-skewed distribution of resolution durations.

## 6. Outlier Detection Using IQR

The Interquartile Range method was used to identify unusually high resolution durations.

**Formula:**

IQR = Q3 - Q1

Upper Bound = Q3 + (1.5 × IQR)

| Measure | Result |
|---|---:|
| Q1 | 0.76 hours |
| Q3 | 21.51 hours |
| IQR | 20.75 hours |
| Upper Bound | 52.64 hours |
| Upper Outliers | 8,871 |

Outliers were flagged for further analysis rather than automatically removed.

## 7. Resolution Time Analysis

Valid resolution durations were analyzed to understand how long complaints took to resolve.

The valid resolution-duration dataset contained 68,461 records.

The analysis examined the following duration intervals:

- 0–1 hour
- 1–6 hours
- 6–12 hours
- 12–24 hours
- 24–48 hours
- 48–72 hours
- Above 72 hours

The distribution showed that many complaints were resolved within the first six hours, while a smaller portion took longer.

## 8. Complaint Type Analysis

Complaint counts were grouped by complaint type to identify categories with higher request volumes.

The major complaint categories included:

- Illegal Parking
- Heat/Hot Water
- Noise – Residential
- Blocked Driveway
- Unsanitary Condition

Illegal Parking had the highest recorded complaint volume in the dataset.

## 9. Borough-wise Analysis

Complaint records were grouped by borough.

| Borough | Complaints |
|---|---:|
| Brooklyn | 30,620 |
| Queens | 22,773 |
| Manhattan | 22,349 |
| Bronx | 20,686 |
| Staten Island | 3,448 |
| Unspecified | 122 |

Brooklyn recorded the highest complaint volume in the dataset.

## 10. Agency Workload Analysis

Complaint records were grouped by agency to understand department workload.

The leading agencies by complaint volume included:

- NYPD – 41,552
- HPD – 28,726
- DSNY – 7,329
- DOT – 6,092
- DEP – 4,796

NYPD recorded the highest complaint workload.

## 11. Time-Based Analysis

Complaint creation dates were used to examine temporal patterns.

The analysis included:

- Weekday-wise complaint distribution.
- Hour-wise complaint distribution.
- Weekday and hour complaint heatmap.

The heatmap helped identify periods with relatively higher and lower complaint volumes.

## 12. Key Observations

1. Brooklyn recorded the highest number of complaints among boroughs.
2. Illegal Parking was the leading complaint category.
3. NYPD had the highest complaint workload.
4. The median resolution duration was lower than the mean, indicating a right-skewed distribution.
5. The weekday-hour heatmap revealed differences in complaint volume across days and hours.

These observations describe patterns in the dataset and do not establish the reasons behind those patterns.

## 13. Conclusion

Python EDA helped understand the structure, quality, distribution, and patterns of the cleaned complaint dataset.

Statistical analysis, outlier detection, grouping, and visualizations provided useful insights for the URBAN PULSE project.

The findings were used to support SQL analysis and the Streamlit dashboard.