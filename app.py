# Load real SKAB dataset
df = pd.read_csv("data.csv", sep=";")

# Sensor columns (exclude timestamp and labels)
sensor_columns = [
    col for col in df.columns
    if col not in ["datetime", "anomaly", "changepoint"]
]

sensor = st.selectbox("Choose a sensor:", sensor_columns)

st.subheader(f"{sensor} Readings")
st.line_chart(df.set_index("datetime")[[sensor]])

st.metric("Latest Reading", df[sensor].iloc[-1])

st.caption("Real readings from the SKAB water pump dataset.")
