import numpy as np
import pandas as pd
import streamlit as st

from components.bike_demand.model import START_DATE, encode_features


# Offsets and scale factors for the UCI hourly dataset.
WEATHER_INPUTS = {
    "temp": ("Temperature (°C)", -8, 47),
    "atemp": ("Feels-like temperature (°C)", -16, 66),
    "hum": ("Relative humidity (%)", 0, 100),
    "windspeed": ("Wind speed (km/h)", 0, 67),
}


def prediction_section(df, feature_columns, training):
    st.subheader("Predict hourly bike rentals")
    if training is None:
        st.error("Resolve duplicate timestamps before predicting demand.")
    else:
        *_, scaler, model = training
        with st.form("bike_demand_prediction"):
            left, right = st.columns(2)
            with left:
                date = st.date_input("Date", value=df["dteday"].max().date(), max_value="2050-12-31")
                hour = st.number_input("Hour (24-hour clock)", 0, 23, 12)
                season = st.selectbox(
                    "Season",
                    sorted(df["season"].unique()),
                    format_func=lambda code: {
                        1: "Winter", 2: "Spring", 3: "Summer", 4: "Fall"
                    }.get(code, str(code)),
                )
                holiday = st.checkbox("Public holiday")
            with right:
                weather = st.selectbox(
                    "Weather",
                    sorted(df["weathersit"].unique()),
                    format_func=lambda code: {
                        1: "Clear or partly cloudy",
                        2: "Mist or cloudy",
                        3: "Light rain or snow",
                        4: "Heavy rain or snow",
                    }.get(code, str(code)),
                )
                weather_values = {}
                for column, (label, offset, scale) in WEATHER_INPUTS.items():
                    values = df[column] * scale + offset
                    minimum = float(np.floor(values.min()))
                    maximum = float(np.ceil(values.max()))
                    value = st.slider(
                        label,
                        min_value=minimum,
                        max_value=max(maximum, minimum + 1.0),
                        value=round(float(values.median()), 1),
                        step=0.1,
                        format="%.1f",
                    )
                    weather_values[column] = [(value - offset) / scale]
            submitted = st.form_submit_button("Predict rentals")
        if submitted:
            weekday = date.weekday()
            observation = pd.DataFrame(
                {
                    "days_since_start": [(pd.Timestamp(date) - START_DATE).days],
                    "season": [season],
                    "mnth": [date.month],
                    "hr": [hour],
                    "holiday": [int(holiday)],
                    "weekday": [(weekday + 1) % 7],
                    "workingday": [int(weekday < 5 and not holiday)],
                    "weathersit": [weather],
                    **weather_values,
                }
            )
            encoded = encode_features(observation).reindex(
                columns=feature_columns, fill_value=0
            )
            estimate = model.predict(scaler.transform(encoded))[0]
            st.metric("Estimated rentals for the hour", f"{max(0, round(estimate)):,}")
