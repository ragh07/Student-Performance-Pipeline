
import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "warehouse" / "student_warehouse.db"

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

@st.cache_data
def load_data():
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(
            "SELECT * FROM student_performance", conn
        )

df = load_data()

st.title("🎓 Student Performance Dashboard")
st.caption("Academic performance analytics | UCI dataset")

# Sidebar filters
st.sidebar.header("Filters")

subjects = st.sidebar.multiselect(
    "Select Subject",
    options=sorted(df["subject"].unique()),
    default=sorted(df["subject"].unique())
)

filtered = df[df["subject"].isin(subjects)]

if filtered.empty:
    st.warning("Please select at least one subject.")
    st.stop()

# Key performance indicators
total = len(filtered)
average_grade = filtered["G3"].mean()
pass_rate = (filtered["G3"] >= 10).mean() * 100
average_absences = filtered["absences"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Course Records", f"{total:,}")
col2.metric("Average Grade", f"{average_grade:.2f}/20")
col3.metric("Pass Rate", f"{pass_rate:.2f}%")
col4.metric("Average Absences", f"{average_absences:.1f}")

st.divider()

# Subject comparison
subject_stats = (
    filtered.groupby("subject", as_index=False)
    .agg(
        average_grade=("G3", "mean"),
        pass_rate=("passed", "mean")
    )
)

subject_stats["pass_rate"] *= 100

left, right = st.columns(2)

with left:
    fig = px.bar(
        subject_stats,
        x="subject",
        y="average_grade",
        color="subject",
        title="Average Final Grade by Subject",
        labels={"average_grade": "Average Grade / 20"}
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.bar(
        subject_stats,
        x="subject",
        y="pass_rate",
        color="subject",
        title="Pass Rate by Subject",
        labels={"pass_rate": "Pass Rate (%)"},
        range_y=[0, 100]
    )
    st.plotly_chart(fig, use_container_width=True)

# Grade distribution
fig = px.histogram(
    filtered,
    x="G3",
    color="subject",
    nbins=21,
    title="Final Grade Distribution",
    labels={"G3": "Final Grade"}
)
st.plotly_chart(fig, use_container_width=True)

# Study time and grades
fig = px.box(
    filtered,
    x="studytime",
    y="G3",
    color="subject",
    title="Study Time vs Final Grade",
    labels={
        "studytime": "Study Time Category (1–4)",
        "G3": "Final Grade"
    }
)
st.plotly_chart(fig, use_container_width=True)

# Absences and grades
fig = px.scatter(
    filtered,
    x="absences",
    y="G3",
    color="subject",
    title="Absences vs Final Grade",
    labels={
        "absences": "Number of Absences",
        "G3": "Final Grade"
    }
)
st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Each row represents a course record, not necessarily "
    "a unique student. LMS activity data is simulated."
)
