
import streamlit as st
import pandas as pd

# Configure dashboard
st.set_page_config(
    page_title="URBAN PULSE",
    page_icon="🏙️",
    layout="wide"
)

# Load cleaned dataset
try:
    df = pd.read_csv("data/URBAN_PULSE_Cleaned_Data.csv")
except FileNotFoundError:
    st.error("Cleaned dataset file not found.")
    st.stop()
except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()

# Validate required columns
required_columns = [
    "unique_key", "created_date", "agency",
    "complaint_type", "borough", "status",
    "resolution_hours"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

# Convert data types
df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

# Sidebar navigation
st.sidebar.title("URBAN PULSE")
st.sidebar.subheader("Analyst Navigation")

page = st.sidebar.radio(
    "Select Dashboard Page",
    [
        "Overview",
        "Complaint Analysis",
        "Agency Analysis",
        "Borough Analysis"
    ]
)

# Dashboard title
st.title("URBAN PULSE")
st.subheader("Citizen Complaint Intelligence & Resolution Analytics")

# Global filters
st.header("Complaint Filters")

col1, col2, col3 = st.columns(3)

valid_dates = df["created_date"].dropna()

if valid_dates.empty:
    st.error("No valid creation dates available.")
    st.stop()

with col1:
    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()

    selected_dates = st.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

with col2:
    borough_options = sorted(
        df["borough"].dropna().unique().tolist()
    )

    selected_boroughs = st.multiselect(
        "Select Borough",
        borough_options,
        default=borough_options
    )

with col3:
    complaint_options = sorted(
        df["complaint_type"].dropna().unique().tolist()
    )

    selected_complaints = st.multiselect(
        "Select Complaint Type",
        complaint_options,
        default=complaint_options
    )

# Apply filters
filtered_df = df.copy()

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        filtered_df["created_date"].dt.date.between(
            start_date, end_date
        )
    ]

# Apply Borough filter only when a borough is selected
if selected_boroughs:
    filtered_df = filtered_df[
        filtered_df["borough"].isin(selected_boroughs)
    ]

# Apply Complaint Type filter only when a complaint type is selected
if selected_complaints:
    filtered_df = filtered_df[
        filtered_df["complaint_type"].isin(selected_complaints)
    ]

# Calculate KPIs
total_requests = filtered_df["unique_key"].nunique()

closed_mask = (
    filtered_df["status"].astype("string").str.strip().str.lower()
    == "closed"
)

closed_rows = closed_mask.sum()
open_requests = len(filtered_df) - closed_rows

closure_rate = (
    closed_rows / len(filtered_df) * 100
    if len(filtered_df) > 0 else 0
)

# Valid resolution duration
if "duration_quality" in filtered_df.columns:
    valid_mask = (
        filtered_df["duration_quality"]
        .astype("string").str.strip().str.lower() == "valid"
    )
else:
    valid_mask = pd.Series(True, index=filtered_df.index)

valid_duration = filtered_df[
    valid_mask
    & filtered_df["resolution_hours"].notna()
    & (filtered_df["resolution_hours"] >= 0)
]

median_resolution = (
    valid_duration["resolution_hours"].median()
    if not valid_duration.empty else 0
)

over_72_hours = (
    (valid_duration["resolution_hours"] > 72).sum()
    / len(valid_duration) * 100
    if not valid_duration.empty else 0
)

st.success("Cleaned dataset loaded successfully!")

# OVERVIEW PAGE
if page == "Overview":

    st.header("Key Performance Indicators")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Requests", f"{total_requests:,}")
    col2.metric("Recorded Closure", f"{closure_rate:.2f}%")
    col3.metric("Open Requests", f"{open_requests:,}")
    col4.metric("Median Resolution", f"{median_resolution:.2f} hrs")
    col5.metric("Over 72 Hours", f"{over_72_hours:.2f}%")

    st.header("Complaint Records Preview")
    st.write("Filtered Records:", f"{len(filtered_df):,}")

    if filtered_df.empty:
        st.info("No records match the selected filters.")
    else:
        st.dataframe(
            filtered_df.head(10),
            use_container_width=True
        )
    # Resolution Time Distribution
    st.header("Resolution Time Distribution")

    # Select only valid, non-negative resolution durations
    valid_hours = filtered_df.loc[
        filtered_df["resolution_hours"].notna()
        & (filtered_df["resolution_hours"] >= 0),
        "resolution_hours"
    ]

    if valid_hours.empty:
        st.info("No valid resolution time data available.")
    else:
        # Group resolution hours into time intervals
        resolution_bins = pd.cut(
            valid_hours,
            bins=[0, 1, 6, 12, 24, 48, 72, float("inf")],
            labels=[
                "0–1 hrs", "1–6 hrs", "6–12 hrs",
                "12–24 hrs", "24–48 hrs", "48–72 hrs",
                "Above 72 hrs"
            ],
            include_lowest=True
        )

        # Count complaints in each resolution time interval
        resolution_summary = resolution_bins.value_counts().sort_index()

        # Display the distribution as a bar chart
        st.bar_chart(resolution_summary)
    # Weekday and Hour Complaint Heatmap
    st.header("Weekday and Hour Complaint Heatmap")

    # Keep records with valid creation dates
    time_data = filtered_df.loc[
        filtered_df["created_date"].notna(),
        ["created_date"]
    ].copy()

    if time_data.empty:
        st.info("No valid date information available.")
    else:
        # Extract weekday and hour from complaint creation date
        time_data["Weekday"] = time_data["created_date"].dt.day_name()
        time_data["Hour"] = time_data["created_date"].dt.hour

        # Define weekday order from Monday to Sunday
        weekday_order = [
            "Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturday", "Sunday"
        ]

        # Count complaints for each weekday and hour
        heatmap_data = pd.crosstab(
            time_data["Weekday"],
            time_data["Hour"]
        )

        # Display all weekdays and all 24 hours
        heatmap_data = heatmap_data.reindex(
            index=weekday_order,
            columns=range(24),
            fill_value=0
        )

                # Create a graphical heatmap using Matplotlib
        import matplotlib.pyplot as plt

        # Set the chart size
        fig, ax = plt.subplots(figsize=(16, 6))

        # Display complaint counts using a blue-to-red colour scale
        image = ax.imshow(
            heatmap_data.values,
            cmap="coolwarm",
            aspect="auto"
        )

        # Add weekday labels on the Y-axis
        ax.set_yticks(range(len(heatmap_data.index)))
        ax.set_yticklabels(heatmap_data.index)

        # Add hour labels on the X-axis
        ax.set_xticks(range(24))
        ax.set_xticklabels(range(24))

        # Add a title and axis labels
        ax.set_title("Weekday and Hour Complaint Heatmap")
        ax.set_xlabel("Hour of Day")
        ax.set_ylabel("Weekday")

        # Display complaint counts inside each heatmap cell
        for row in range(len(heatmap_data.index)):
            for col in range(24):
                value = heatmap_data.iloc[row, col]
                ax.text(
                    col, row, str(value),
                    ha="center",
                    va="center",
                    fontsize=7
                )

        # Add a colour bar to show complaint volume
        fig.colorbar(image, ax=ax, label="Number of Complaints")

        # Adjust spacing and display the chart
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
# COMPLAINT ANALYSIS PAGE
elif page == "Complaint Analysis":

    st.header("Complaint Analysis")

    if filtered_df.empty:
        st.info("No complaint data available.")
    else:
        complaint_summary = (
            filtered_df.groupby("complaint_type")
            .size()
            .reset_index(name="Total Complaints")
            .sort_values("Total Complaints", ascending=False)
        )

        st.subheader("Complaint Type Summary")
        st.dataframe(
            complaint_summary,
            use_container_width=True
        )
  # Display the top 10 complaint types as a bar chart
        st.subheader("Top 10 Complaint Types")

        # Select the 10 complaint categories with the highest complaint counts
        top_complaints = complaint_summary.head(10)

        # Create a bar chart to compare complaint counts
        st.bar_chart(
            top_complaints.set_index("complaint_type")["Total Complaints"]
        )
# AGENCY ANALYSIS PAGE
elif page == "Agency Analysis":

    st.header("Agency Analysis")

    if filtered_df.empty:
        st.info("No agency data available.")
    else:
        agency_summary = (
            filtered_df.groupby("agency")
            .size()
            .reset_index(name="Total Complaints")
            .sort_values("Total Complaints", ascending=False)
        )

        st.subheader("Agency Workload Summary")
        st.dataframe(
            agency_summary,
            use_container_width=True
        )
        # Display the top 10 agencies based on complaint volume
        st.subheader("Top 10 Agency Workload")

        # Select the 10 agencies with the highest complaint counts
        top_agencies = agency_summary.head(10)

        # Create a bar chart to compare agency workloads
        st.bar_chart(
            top_agencies.set_index("agency")["Total Complaints"]
        )
# BOROUGH ANALYSIS PAGE
elif page == "Borough Analysis":

    st.header("Borough Analysis")

    if filtered_df.empty:
        st.info("No borough data available.")
    else:
        borough_summary = (
            filtered_df.groupby("borough")
            .size()
            .reset_index(name="Total Complaints")
            .sort_values("Total Complaints", ascending=False)
        )

        st.subheader("Borough Complaint Summary")
        st.dataframe(
            borough_summary,
            use_container_width=True
        )
      # Display borough-wise complaint distribution as a bar chart
        st.subheader("Borough-wise Complaint Distribution")

        # Use borough names as labels and complaint counts as bar values
        st.bar_chart(
            borough_summary.set_index("borough")["Total Complaints"]
        )
# KPI interpretation
st.caption(
    "Closure rate is based on recorded status and does not measure "
    "citizen satisfaction. The 72-hour threshold is a project-defined "
    "analytical threshold, not an official service-level standard."
)
