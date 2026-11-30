import pandas as pd
import streamlit as st

from components.student_performance.dataset import (
    BINARY_FEATURES, EARLY_FEATURES, FEATURE_LABELS, GRADE_FEATURES, PASS_GRADE,
    STUDY_HOURS, TRAVEL_TIME,
)
from components.student_performance.model import model_inputs


def prediction_section(early, grades, data):
    use_grades = st.toggle("Use first- and second-period grades")
    st.caption(
        "Enter absences known at the time of scoring. The dataset does not identify "
        "when its absence totals were recorded, so the grade-free evaluation does "
        "not establish start-of-term performance."
    )
    with st.form("student_risk_prediction"):
        study, support = st.columns(2)
        with study:
            values = {
                "studytime": st.selectbox("Weekly study time", list(STUDY_HOURS), format_func=STUDY_HOURS.get),
                "traveltime": st.selectbox("Travel time to school", list(TRAVEL_TIME), format_func=TRAVEL_TIME.get),
                "absences": st.number_input("Absences so far", 0, int(data["absences"].max()), 0),
                "failures": st.selectbox("Previous class failures", sorted(data["failures"].unique())),
            }
            if use_grades:
                for feature in GRADE_FEATURES:
                    values[feature] = st.number_input(FEATURE_LABELS[feature], 0, 20, PASS_GRADE)
        with support:
            for feature in BINARY_FEATURES:
                values[feature] = "yes" if st.checkbox(FEATURE_LABELS[feature]) else "no"
        submitted = st.form_submit_button("Predict risk")

    if submitted:
        model, features = (grades, EARLY_FEATURES + GRADE_FEATURES) if use_grades else (early, EARLY_FEATURES)
        at_risk = model.predict(model_inputs(pd.DataFrame([values]), features))[0]
        st.metric("Predicted outcome", "At risk" if at_risk else "Meets cutoff")
