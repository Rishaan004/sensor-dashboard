import streamlit as st
import pandas as pd

st.set_page_config(page_title="SKAB Sensor Dashboard", page_icon="🏭")

st.title("🏭 SKAB Water Pump Sensor Dashboard")
st.write("Explore real sensor readings from an industrial water pump.")

# Load real SKAB dataset
df = pd.read_csv("data.csv", sep=";")

# Convert timestamps
df["datetime"] = pd.to_datetime(df["datetime"])

# Get sensor names automatically
sensor_columns = [
    col for col in df.columns
    if col not in ["datetime", "anomaly", "changepoint"]
]

# Sensor selection
sensor = st.selectbox("Choose a sensor:", sensor_columns)

# Display chart
st.subheader(f"{sensor} Readings")
st.line_chart(df.set_index("datetime")[[sensor]])

# Latest reading
st.metric("Latest Reading", df[sensor].iloc[-1])

st.caption("Source: SKAB (Skoltech Anomaly Benchmark) dataset.")
