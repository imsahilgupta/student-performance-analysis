
from pathlib import Path

import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

# Get the folder where app.py is located
PROJECT_DIR = Path(__file__).resolve().parent

# First, try to load the cleaned dataset
CLEANED_FILE = PROJECT_DIR / "outputs" / "student_performance_cleaned.csv"

# If cleaned data is not available, use the original dataset
ORIGINAL_FILE = PROJECT_DIR / "data" / "student-mat.csv"


@st.cache_data
def load_data():
    if CLEANED_FILE.exists():
        data = pd.read_csv(CLEANED_FILE)

    elif ORIGINAL_FILE.exists():
        data = pd.read_csv(ORIGINAL_FILE, sep=";")

    else:
        raise FileNotFoundError(
            "Dataset not found. Check your data and outputs folders."
        )

    # Make sure the result column exists
    if "result" not in data.columns:
        data["result"] = np.where(
            data["G3"] >= 10,
            "Pass",
            "Fail"
        )

    return data


try:
    df = load_data()

except Exception as error:
    st.error(f"Could not load dataset: {error}")
    st.stop()


# --------------------------------------------------
# 3. SIDEBAR
# --------------------------------------------------

st.sidebar.title("Student Dashboard")

st.sidebar.write(
    "Explore student performance using interactive filters."
)

st.sidebar.markdown("---")

st.sidebar.subheader("Filter Students")

# Study-time filter
studytime_options = sorted(df["studytime"].dropna().unique())

selected_studytime = st.sidebar.multiselect(
    "Select Study Time Category",
    options=studytime_options,
    default=studytime_options
)

# Result filter
result_options = sorted(df["result"].dropna().unique())

selected_results = st.sidebar.multiselect(
    "Select Student Result",
    options=result_options,
    default=result_options
)


# --------------------------------------------------
# 4. FILTER DATA
# --------------------------------------------------

filtered_df = df[
    df["studytime"].isin(selected_studytime)
    & df["result"].isin(selected_results)
].copy()


# --------------------------------------------------
# 5. DASHBOARD TITLE
# --------------------------------------------------

st.title("📊 Student Performance Dashboard")

st.write(
    "Analyze mathematics student grades, study time, "
    "absences, and academic performance."
)

st.markdown("---")


# --------------------------------------------------
# 6. KEY PERFORMANCE INDICATORS
# --------------------------------------------------

total_students = len(filtered_df)

average_grade = (
    filtered_df["G3"].mean()
    if total_students > 0
    else 0
)

passed_students = (
    filtered_df["G3"].ge(10).sum()
    if total_students > 0
    else 0
)

failed_students = (
    filtered_df["G3"].lt(10).sum()
    if total_students > 0
    else 0
)

pass_percentage = (
    passed_students / total_students * 100
    if total_students > 0
    else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Students",
    total_students
)

col2.metric(
    "Average Grade",
    f"{average_grade:.2f}"
)

col3.metric(
    "Pass Rate",
    f"{pass_percentage:.2f}%"
)

col4.metric(
    "Failed Students",
    failed_students
)


# --------------------------------------------------
# 7. PASS AND FAIL ANALYSIS
# --------------------------------------------------

st.markdown("---")

st.header("Pass and Fail Analysis")

if total_students > 0:

    result_counts = filtered_df["result"].value_counts()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Student Results")

        st.bar_chart(result_counts)

    with col2:

        st.subheader("Pass and Fail Distribution")

        fig, ax = plt.subplots()

        ax.pie(
            result_counts.values,
            labels=result_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Student Result Percentage")

        st.pyplot(fig)

        plt.close(fig)

else:
    st.warning("No students match your selected filters.")


# --------------------------------------------------
# 8. STUDY TIME ANALYSIS
# --------------------------------------------------

st.markdown("---")

st.header("Study Time Analysis")

if total_students > 0:

    studytime_analysis = (
        filtered_df.groupby("studytime")["G3"]
        .mean()
        .reset_index()
    )

    studytime_analysis.columns = [
        "Study Time Category",
        "Average Final Grade"
    ]

    st.subheader("Average Grade by Study Time")

    st.bar_chart(
        studytime_analysis.set_index(
            "Study Time Category"
        )
    )

    st.dataframe(
        studytime_analysis,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# 9. ABSENCES ANALYSIS
# --------------------------------------------------

st.markdown("---")

st.header("Absences Analysis")

if total_students > 0:

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.scatterplot(
        data=filtered_df,
        x="absences",
        y="G3",
        ax=ax
    )

    ax.set_title("School Absences vs Final Grade")

    ax.set_xlabel("Number of Absences")

    ax.set_ylabel("Final Grade")

    st.pyplot(fig)

    plt.close(fig)


# --------------------------------------------------
# 10. GRADE DISTRIBUTION
# --------------------------------------------------

st.markdown("---")

st.header("Grade Distribution")

if total_students > 0:

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.histplot(
        data=filtered_df,
        x="G3",
        bins=20,
        kde=True,
        ax=ax
    )

    ax.set_title("Distribution of Final Grades")

    ax.set_xlabel("Final Grade")

    ax.set_ylabel("Number of Students")

    st.pyplot(fig)

    plt.close(fig)


# --------------------------------------------------
# 11. STUDENT DATA TABLE
# --------------------------------------------------

st.markdown("---")

st.header("Student Records")

search_text = st.text_input(
    "Search student records by column values"
)

if search_text:

    search_text = search_text.lower()

    searchable_df = filtered_df.astype(str)

    mask = searchable_df.apply(
        lambda column: column.str.lower().str.contains(
            search_text,
            na=False
        )
    ).any(axis=1)

    display_df = filtered_df[mask]

else:

    display_df = filtered_df


st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# 12. DOWNLOAD FILTERED DATA
# --------------------------------------------------

csv_data = display_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Student Data",
    data=csv_data,
    file_name="filtered_student_data.csv",
    mime="text/csv"
)


# --------------------------------------------------
# 13. FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "Student Performance Analysis | "
    "Python, Pandas, Streamlit, Matplotlib, Seaborn"
)
