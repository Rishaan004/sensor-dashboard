
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sensor Dashboard", page_icon="🏭")

st.title("🏭 Factory Sensor Dashboard")
st.write("Select a sensor to view its readings.")

# Sample sensor data
data = {
    "Time": ["9 AM", "10 AM", "11 AM", "12 PM", "1 PM", "2 PM"],
    "Temperature": [25, 27, 29, 28, 32, 30],
    "Pressure": [100, 103, 101, 106, 104, 108],
    "Humidity": [55, 58, 57, 62, 60, 64]
}

df = pd.DataFrame(data)

# Sensor dropdown
sensor = st.selectbox(
    "Choose a sensor:",
    ["Temperature", "Pressure", "Humidity"]
)

# Show selected sensor chart
st.subheader(f"{sensor} Readings")
st.line_chart(df.set_index("Time")[[sensor]])

# Show latest reading
st.metric("Latest Reading", df[sensor].iloc[-1])

st.caption("Demo using sample sensor data.")
