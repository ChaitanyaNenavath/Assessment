import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="HappyRobot Carrier Dashboard",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Inbound Carrier Sales Dashboard")

# --------------------------------
# DATABASE CONNECTION
# --------------------------------

conn = sqlite3.connect("../backend/calls.db")

try:
    df = pd.read_sql(
        "SELECT * FROM calls",
        conn
    )

except Exception:
    df = pd.DataFrame(
        columns=[
            "id",
            "mc_number",
            "load_id",
            "outcome",
            "sentiment",
            "final_rate"
        ]
    )

# --------------------------------
# METRICS
# --------------------------------

total_calls = len(df)

booked_calls = len(
    df[df["outcome"] == "BOOKED"]
)

failed_calls = len(
    df[df["outcome"] == "NEGOTIATION_FAILED"]
)

avg_rate = (
    round(df["final_rate"].mean(), 2)
    if total_calls > 0
    else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Calls",
    total_calls
)

col2.metric(
    "Booked Loads",
    booked_calls
)

col3.metric(
    "Failed Negotiations",
    failed_calls
)

col4.metric(
    "Average Rate",
    f"${avg_rate}"
)

st.divider()

# --------------------------------
# OUTCOME CHART
# --------------------------------

st.subheader("Call Outcome Breakdown")

if total_calls > 0:

    outcome_counts = (
        df["outcome"]
        .value_counts()
        .reset_index()
    )

    outcome_counts.columns = [
        "Outcome",
        "Count"
    ]

    fig = px.pie(
        outcome_counts,
        names="Outcome",
        values="Count",
        title="Call Outcomes"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# --------------------------------
# SENTIMENT ANALYSIS
# --------------------------------

st.subheader("Carrier Sentiment")

if total_calls > 0:

    sentiment_counts = (
        df["sentiment"]
        .value_counts()
        .reset_index()
    )

    sentiment_counts.columns = [
        "Sentiment",
        "Count"
    ]

    fig = px.bar(
        sentiment_counts,
        x="Sentiment",
        y="Count",
        title="Carrier Sentiment"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# --------------------------------
# LOAD PERFORMANCE
# --------------------------------

st.subheader("Load Performance")

if total_calls > 0:

    load_stats = (
        df.groupby("load_id")
        .size()
        .reset_index(name="Bookings")
    )

    fig = px.bar(
        load_stats,
        x="load_id",
        y="Bookings",
        title="Bookings by Load"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# --------------------------------
# CALL TABLE
# --------------------------------

st.subheader("Call Records")

st.dataframe(
    df,
    use_container_width=True
)

# --------------------------------
# SUCCESS RATE
# --------------------------------

st.subheader("Booking Success Rate")

if total_calls > 0:

    success_rate = round(
        (booked_calls / total_calls) * 100,
        2
    )

    st.progress(
        int(success_rate)
    )

    st.write(
        f"Booking Rate: {success_rate}%"
    )

else:

    st.info(
        "No call data available yet."
    )