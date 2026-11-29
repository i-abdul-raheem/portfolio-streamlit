from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


REQUIRED = {
    "instant",
    "dteday",
    "season",
    "yr",
    "mnth",
    "hr",
    "holiday",
    "weekday",
    "workingday",
    "weathersit",
    "temp",
    "atemp",
    "hum",
    "windspeed",
    "casual",
    "registered",
    "cnt",
}


def load_dataset(page_dir):
    paths = [
        page_dir / "hour.csv",
        page_dir / "data" / "hour.csv",
        page_dir.parent / "data" / "hour.csv",
        Path.cwd() / "data" / "hour.csv",
    ]
    local = next((p for p in paths if p.is_file()), None)
    if local is None:
        st.info(
            "Place the original Bike Sharing dataset (hour.csv) in the data folder "
            "or next to the Bike Demand page file."
        )
        st.stop()
    try:
        raw = pd.read_csv(local)
    except Exception as exc:
        st.error(f"Unable to read CSV: {exc}")
        st.stop()
    missing = REQUIRED - set(raw.columns)
    if missing:
        st.error("Missing required columns: " + ", ".join(sorted(missing)))
        st.stop()
    raw = raw[[c for c in raw.columns if c in REQUIRED]].copy()
    nulls = raw.isna().sum()
    try:
        raw["dteday"] = pd.to_datetime(raw["dteday"], errors="raise")
        for col in REQUIRED - {"dteday"}:
            raw[col] = pd.to_numeric(raw[col], errors="raise")
    except (ValueError, TypeError) as exc:
        st.error(f"Invalid date or numeric value: {exc}")
        st.stop()
    if (
        len(raw) < 10
        or raw.isna().any().any()
        or not np.isfinite(raw.drop(columns="dteday").to_numpy()).all()
    ):
        st.error(
            "Model training requires at least 10 rows, valid dates, and finite, nonmissing numeric values."
        )
        st.dataframe(nulls.rename("Missing values"))
        st.stop()
    if (
        not raw["hr"].isin(range(24)).all()
        or not raw["mnth"].isin(range(1, 13)).all()
        or not raw["weekday"].isin(range(7)).all()
    ):
        st.error("Invalid hour, month or weekday codes.")
        st.stop()
    return raw, nulls
