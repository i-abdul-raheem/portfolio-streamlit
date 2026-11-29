from pathlib import Path

import streamlit as st

from components.bike_demand.dataset import load_dataset
from components.bike_demand.eda import eda_section
from components.bike_demand.evaluation import evaluation_section
from components.bike_demand.features import features_section
from components.bike_demand.model import prepare, train
from components.bike_demand.overview import overview_section
from components.bike_demand.prediction import prediction_section
from components.bike_demand.sidebar import sidebar_section


st.set_page_config(page_title="Bike Demand Prediction", layout="wide")
st.title("Bike Demand Prediction")
st.markdown(
    "Explore hourly bike rentals, inspect feature engineering, and evaluate a chronological Linear Regression baseline."
)
test_size = sidebar_section()

raw, nulls = load_dataset(Path(__file__).resolve().parent)
duplicates = int(raw.duplicated(subset=["dteday", "hr"]).sum())
df, X, X_encoded, y = prepare(raw)
overview_section(df, nulls, duplicates)

training = train(X_encoded, y, test_size) if not duplicates else None
eda, features, results, prediction = st.tabs(
    ["Dataset & EDA", "Feature engineering", "Model evaluation", "Predict demand"]
)
with eda:
    eda_section(df, nulls)
with features:
    features_section(X, X_encoded)
with results:
    evaluation_section(df, training)
with prediction:
    prediction_section(df, X_encoded.columns, training)
