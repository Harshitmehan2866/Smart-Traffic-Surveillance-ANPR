
import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Smart Traffic Surveillance",
    page_icon="🚦",
    layout="wide"
)

st.title("🚦 Smart Traffic Surveillance & ANPR")
st.caption("AI-powered vehicle detection, number plate recognition and zone monitoring")

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = BASE_DIR / "reports" / "traffic_records.csv"
IMAGE_PATH = BASE_DIR / "evidence" / "violation_evidence.jpg"

if os.path.exists(CSV_PATH):
    df = pd.read_csv(CSV_PATH)

    total = len(df)
    violations = (df["Status"] == "POTENTIAL VIOLATION").sum()
    normal = (df["Status"] == "NORMAL").sum()
    plates = df["Plate Number"].ne("Not detected").sum()

    st.subheader("Traffic Monitoring Overview")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Vehicles", total)
    col2.metric("Potential Violations", violations)
    col3.metric("Normal Vehicles", normal)
    col4.metric("Readable Plates", plates)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Vehicle Type Distribution")
        fig, ax = plt.subplots()
        df["Vehicle Type"].value_counts().plot(kind="bar", ax=ax)
        ax.set_xlabel("Vehicle Type")
        ax.set_ylabel("Count")
        st.pyplot(fig)

    with right:
        st.subheader("Zone Monitoring")
        fig, ax = plt.subplots()
        df["Status"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax)
        ax.set_ylabel("")
        st.pyplot(fig)

    st.divider()
    st.subheader("Recognized Traffic Records")
    st.dataframe(df, use_container_width=True)

    st.download_button(
        "Download Traffic Report CSV",
        data=df.to_csv(index=False),
        file_name="traffic_report.csv",
        mime="text/csv"
    )

    st.divider()
    st.subheader("Violation Evidence")

    if os.path.exists(IMAGE_PATH):
        st.image(IMAGE_PATH, caption="Traffic surveillance evidence")

else:
    st.error("Traffic records CSV not found.")

st.divider()
st.caption("Academic demonstration prototype | Smart Traffic Surveillance & ANPR")
