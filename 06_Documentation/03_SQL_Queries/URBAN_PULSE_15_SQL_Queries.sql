USE urban_pulse_db;

SELECT COUNT(*) AS total_records
FROM service_requests;

-- Check total and distinct request IDs
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT unique_key) AS unique_records,
    COUNT(*) - COUNT(DISTINCT unique_key) AS duplicate_ids
FROM urban_pulse_db.service_requests;

-- Task 1: Total Distinct Request Volume

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT unique_key) AS distinct_requests
FROM urban_pulse_db.service_requests;


-- Task 2: Find the top 10 complaint categories
SELECT
    complaint_type,
    COUNT(*) AS complaint_count
FROM service_requests
GROUP BY complaint_type
ORDER BY complaint_count DESC
LIMIT 10;

-- Task 3: Agency workload distribution
SELECT
    agency,
    COUNT(*) AS complaint_count
FROM service_requests
GROUP BY agency
ORDER BY complaint_count DESC;

-- Task 4: Complaint volume by borough
SELECT
    borough,
    COUNT(*) AS complaint_count
FROM service_requests
GROUP BY borough
ORDER BY complaint_count DESC;

-- Task 5: Monthly complaint trend
SELECT
    DATE_FORMAT(created_date, '%Y-%m') AS complaint_month,
    COUNT(*) AS complaint_count
FROM service_requests
WHERE created_date IS NOT NULL
GROUP BY DATE_FORMAT(created_date, '%Y-%m')
ORDER BY complaint_month;

-- Check the created_date range and distinct dates
SELECT
    MIN(created_date) AS earliest_date,
    MAX(created_date) AS latest_date,
    COUNT(DISTINCT created_date) AS distinct_dates,
    COUNT(*) AS total_records
FROM service_requests;


-- Task 6: Complaint demand by weekday and hour
SELECT
    DAYNAME(created_date) AS weekday_name,
    DAYOFWEEK(created_date) AS weekday_number,
    HOUR(created_date) AS complaint_hour,
    COUNT(*) AS complaint_count
FROM service_requests
WHERE created_date IS NOT NULL
GROUP BY
    DAYNAME(created_date),
    DAYOFWEEK(created_date),
    HOUR(created_date)
ORDER BY
    weekday_number,
    complaint_hour;

-- Task 7: Distribution of recorded request statuses
SELECT
    status,
    COUNT(*) AS complaint_count
FROM service_requests
GROUP BY status
ORDER BY complaint_count DESC;

-- Task 8: Descriptive Statistics for Valid Resolution Durations
SELECT
    COUNT(resolution_hours) AS valid_records,
    AVG(resolution_hours) AS mean_hours,
    MIN(resolution_hours) AS minimum_hours,
    MAX(resolution_hours) AS maximum_hours,
    STDDEV_SAMP(resolution_hours) AS standard_deviation,
    VAR_SAMP(resolution_hours) AS variance
FROM service_requests
WHERE duration_quality = 'Valid'
  AND resolution_hours IS NOT NULL;


-- Task 9: Median resolution duration by complaint category
SELECT
    complaint_type,
    COUNT(*) AS valid_records,
    APPROX_PERCENTILE(resolution_hours, 50) AS median_hours
FROM service_requests
WHERE duration_quality = 'Valid'
  AND resolution_hours IS NOT NULL
GROUP BY complaint_type
ORDER BY median_hours DESC;

-- Task 10: Median resolution duration by agency
SELECT
    agency,
    COUNT(*) AS valid_records,
    APPROX_PERCENTILE(resolution_hours, 50) AS median_hours
FROM service_requests
WHERE duration_quality = 'Valid'
  AND resolution_hours IS NOT NULL
GROUP BY agency
ORDER BY median_hours DESC;

-- Task 11: IQR-based outlier investigation
WITH quartiles AS (
    SELECT
        COUNT(*) AS valid_records,
        APPROX_PERCENTILE(resolution_hours, 25) AS q1,
        APPROX_PERCENTILE(resolution_hours, 50) AS median_hours,
        APPROX_PERCENTILE(resolution_hours, 75) AS q3
    FROM service_requests
    WHERE duration_quality = 'Valid'
      AND resolution_hours IS NOT NULL
),
iqr_values AS (
    SELECT
        valid_records,
        q1,
        median_hours,
        q3,
        q3 - q1 AS iqr
    FROM quartiles
)
SELECT
    valid_records,
    q1,
    median_hours,
    q3,
    iqr,
    q1 - (1.5 * iqr) AS lower_bound,
    q3 + (1.5 * iqr) AS upper_bound
FROM iqr_values;

-- Count upper outliers using the IQR upper bound

WITH quartiles AS (
    SELECT
        APPROX_PERCENTILE(resolution_hours, 25) AS q1,
        APPROX_PERCENTILE(resolution_hours, 75) AS q3
    FROM service_requests
    WHERE duration_quality = 'Valid'
      AND resolution_hours IS NOT NULL
),
bounds AS (
    SELECT
        q1,
        q3,
        q3 - q1 AS iqr,
        q3 + (1.5 * (q3 - q1)) AS upper_bound
    FROM quartiles
)
SELECT
    COUNT(*) AS upper_outlier_count
FROM service_requests
CROSS JOIN bounds
WHERE duration_quality = 'Valid'
  AND resolution_hours > bounds.upper_bound;

-- Task 12: Resolution time distribution
SELECT
    COUNT(*) AS valid_records,
    AVG(resolution_hours) AS mean_hours,
    APPROX_PERCENTILE(resolution_hours, 50) AS median_hours,
    STDDEV_SAMP(resolution_hours) AS std_deviation,
    MIN(resolution_hours) AS minimum_hours,
    MAX(resolution_hours) AS maximum_hours
FROM service_requests
WHERE duration_quality = 'Valid'
  AND resolution_hours IS NOT NULL;

-- Task 13: Geographic complaint concentration
SELECT
    borough,
    COUNT(*) AS complaint_count,
    COUNT(latitude) AS records_with_latitude,
    COUNT(longitude) AS records_with_longitude
FROM service_requests
WHERE latitude IS NOT NULL
  AND longitude IS NOT NULL
GROUP BY borough
ORDER BY complaint_count DESC;

-- Task 14: Recorded closure-rate comparison by agency
SELECT
    agency,
    COUNT(*) AS total_requests,
    SUM(CASE
        WHEN status = 'Closed' THEN 1
        ELSE 0
    END) AS closed_requests,
    ROUND(
        100.0 * SUM(CASE
            WHEN status = 'Closed' THEN 1
            ELSE 0
        END) / COUNT(*),
        2
    ) AS closure_rate_percentage
FROM service_requests
GROUP BY agency
ORDER BY closure_rate_percentage DESC;

-- Task 15: High complaint volume and long median resolution

SELECT
    v.complaint_type,
    v.total_requests,
    m.valid_records,
    m.median_hours
FROM
(
    -- Count all complaints in each category
    SELECT
        complaint_type,
        COUNT(*) AS total_requests
    FROM service_requests
    GROUP BY complaint_type
) v
JOIN
(
    -- Calculate median using valid resolution durations
    SELECT
        complaint_type,
        COUNT(*) AS valid_records,
        APPROX_PERCENTILE(resolution_hours, 50) AS median_hours
    FROM service_requests
    WHERE duration_quality = 'Valid'
      AND resolution_hours IS NOT NULL
    GROUP BY complaint_type
    HAVING COUNT(*) >= 100
) m
ON v.complaint_type = m.complaint_type
ORDER BY v.total_requests DESC;