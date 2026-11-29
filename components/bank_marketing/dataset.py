from pathlib import Path

import pandas as pd
import streamlit as st


DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "bank-full.csv"
NUMERIC = ["age", "balance", "day", "campaign", "pdays", "previous"]
CATEGORICAL = [
    "job", "marital", "education", "default", "housing", "loan", "contact", "month", "poutcome"
]
FEATURES = NUMERIC + CATEGORICAL
TARGET = "y"
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()


@st.cache_data
def read_dataset(path, modified_at):
    data = pd.read_csv(path, sep=";")
    missing = set(FEATURES + [TARGET, "duration"]) - set(data.columns)
    if missing:
        raise ValueError(f"Missing columns in bank-full.csv: {', '.join(sorted(missing))}")
    if set(data[TARGET].dropna()) != {"no", "yes"} or data[TARGET].isna().any():
        raise ValueError("The subscription column must contain both yes and no values.")
    for column in NUMERIC:
        values = pd.to_numeric(data[column], errors="raise")
        if not (values % 1 == 0).all():
            raise ValueError(f"Expected whole numbers in {column}.")
        data[column] = values.astype(int)
    if data[CATEGORICAL].isna().any().any() or not data["month"].isin(MONTHS).all():
        raise ValueError("Check the missing categories and month codes in bank-full.csv.")
    return data


def load_dataset():
    try:
        return read_dataset(DATA_PATH, DATA_PATH.stat().st_mtime_ns)
    except (OSError, ValueError) as error:
        st.error(f"Unable to load data/bank-full.csv. {error}")
        st.stop()
