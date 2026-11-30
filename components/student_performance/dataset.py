from pathlib import Path

import pandas as pd
import streamlit as st


DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "student-por.csv"
PASS_GRADE = 10
STUDY_HOURS = {1: "Under 2 hours", 2: "2–5 hours", 3: "5–10 hours", 4: "Over 10 hours"}
TRAVEL_TIME = {1: "Under 15 minutes", 2: "15–30 minutes", 3: "30–60 minutes", 4: "Over 60 minutes"}
FEATURE_LABELS = {
    "studytime": "Weekly study time",
    "absences": "Absences",
    "failures": "Previous class failures",
    "schoolsup": "Extra school support",
    "famsup": "Family educational support",
    "paid": "Paid Portuguese classes",
    "traveltime": "Travel time to school",
    "higher": "Plans for higher education",
    "internet": "Home internet access",
    "activities": "Extracurricular activities",
    "G1": "First-period grade",
    "G2": "Second-period grade",
}
BINARY_FEATURES = ["schoolsup", "famsup", "paid", "higher", "internet", "activities"]
GRADE_FEATURES = ["G1", "G2"]
EARLY_FEATURES = [name for name in FEATURE_LABELS if name not in GRADE_FEATURES]


@st.cache_data
def read_dataset(path, modified_at):
    data = pd.read_csv(path, sep=";")
    required = set(FEATURE_LABELS) | {"G3", "school", "age"}
    missing = required - set(data.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")
    if data[list(required)].isna().any().any():
        raise ValueError("Required columns contain missing values.")
    for column in required - set(BINARY_FEATURES) - {"school"}:
        data[column] = pd.to_numeric(data[column], errors="raise")
    if not data[BINARY_FEATURES].isin(["yes", "no"]).all().all():
        raise ValueError("Support and student profile flags must contain yes or no.")
    if not data[["G1", "G2", "G3"]].isin(range(21)).all().all():
        raise ValueError("Grades must be whole numbers from 0 to 20.")
    if data["G3"].lt(PASS_GRADE).value_counts().reindex([False, True], fill_value=0).min() < 10:
        raise ValueError("At least 10 records per outcome are needed for the stratified splits.")
    return data


def load_dataset():
    try:
        return read_dataset(DATA_PATH, DATA_PATH.stat().st_mtime_ns)
    except (OSError, ValueError) as error:
        st.error(f"Unable to load data/student-por.csv. {error}")
        st.stop()
