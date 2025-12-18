import streamlit as st
import pandas as pd

st.set_page_config(page_title="Security Log Anomaly Dashboard", layout="wide")

st.title("🔐 Security Log Anomaly Detection")

df = pd.read_csv("data/threat_report.csv")

# Sidebar filter
risk_filter = st.sidebar.multiselect(
    "Select Risk Level",
    options=df["risk_level"].unique(),
    default=df["risk_level"].unique()
)

filtered_df = df[df["risk_level"].isin(risk_filter)]

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric("High Risk", (filtered_df["risk_level"] == "High").sum())
col2.metric("Medium Risk", (filtered_df["risk_level"] == "Medium").sum())
col3.metric("Low Risk", (filtered_df["risk_level"] == "Low").sum())

st.divider()

st.subheader("Detected Events")
st.dataframe(
    filtered_df[
        ["timestamp", "level", "message", "risk_level", "explanation"]
    ],
    use_container_width=True
)
