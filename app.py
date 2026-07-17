
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Smart Energy Demand Forecasting", page_icon="⚡")

st.title("Smart Energy Demand Forecasting")
st.write("This app predicts electricity demand using weather and previous usage data.")

model = joblib.load("model.pkl")
features = joblib.load("feature_columns.pkl")

st.sidebar.header("Enter values")

temp = st.sidebar.number_input("Temperature", value=290.0)
humidity = st.sidebar.number_input("Humidity", value=60.0)
pressure = st.sidebar.number_input("Pressure", value=1015.0)
wind_speed = st.sidebar.number_input("Wind Speed", value=2.0)
clouds_all = st.sidebar.number_input("Cloud Coverage", value=20.0)
rain_1h = st.sidebar.number_input("Rain 1h", value=0.0)
rain_3h = st.sidebar.number_input("Rain 3h", value=0.0)
snow_3h = st.sidebar.number_input("Snow 3h", value=0.0)

hour = st.sidebar.slider("Hour of day", 0, 23, 12)
day_of_week = st.sidebar.slider("Day of week, 0 = Monday and 6 = Sunday", 0, 6, 2)
month = st.sidebar.slider("Month", 1, 12, 7)

if day_of_week in [5, 6]:
    is_weekend = 1
else:
    is_weekend = 0

demand_lag_1 = st.sidebar.number_input("Demand 1 hour ago", value=30000.0)
demand_lag_24 = st.sidebar.number_input("Demand 24 hours ago", value=30000.0)
demand_rolling_24 = st.sidebar.number_input("Average demand last 24 hours", value=30000.0)

input_values = {
    "temp": temp,
    "humidity": humidity,
    "pressure": pressure,
    "wind_speed": wind_speed,
    "clouds_all": clouds_all,
    "rain_1h": rain_1h,
    "rain_3h": rain_3h,
    "snow_3h": snow_3h,
    "hour": hour,
    "day_of_week": day_of_week,
    "month": month,
    "is_weekend": is_weekend,
    "demand_lag_1": demand_lag_1,
    "demand_lag_24": demand_lag_24,
    "demand_rolling_24": demand_rolling_24
}

input_data = pd.DataFrame([input_values])

for col in features:
    if col not in input_data.columns:
        input_data[col] = 0

input_data = input_data[features]

if st.button("Predict Demand"):
    prediction = model.predict(input_data)[0]

    st.subheader("Result")
    st.metric("Predicted Electricity Demand", f"{prediction:,.0f}")

    if prediction > demand_rolling_24 * 1.20:
        st.warning("This looks like unusual high usage.")
    elif prediction < demand_rolling_24 * 0.80:
        st.info("This looks like unusual low usage.")
    else:
        st.success("This looks like normal usage.")
