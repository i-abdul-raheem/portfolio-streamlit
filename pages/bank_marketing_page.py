import streamlit as st

from components.bank_marketing.dataset import load_dataset
from components.bank_marketing.eda import eda_section
from components.bank_marketing.evaluation import evaluation_section
from components.bank_marketing.features import features_section
from components.bank_marketing.model import train
from components.bank_marketing.prediction import prediction_section


st.set_page_config(page_title="Bank Marketing Prediction", layout="wide")
st.title("Bank Marketing Prediction")
st.markdown("Explore historical marketing calls and estimate the chance of a term deposit subscription before a call.")

data = load_dataset()
with st.sidebar:
    st.header("Model settings")
    test_fraction = st.slider("Test data (%)", 10, 40, 20, 5) / 100
    st.caption("The latest records are held out for testing.")

try:
    model, y_test, probabilities = train(data, test_fraction)
except ValueError as error:
    st.error(str(error))
    st.stop()

eda, features, evaluation, prediction = st.tabs(
    ["Dataset & EDA", "Feature engineering", "Model evaluation", "Predict subscription"]
)
with eda:
    eda_section(data)
with features:
    features_section()
with evaluation:
    evaluation_section(len(data), y_test, probabilities)
with prediction:
    prediction_section(model, data)
