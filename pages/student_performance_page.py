import streamlit as st

from components.student_performance.dataset import PASS_GRADE, load_dataset
from components.student_performance.eda import eda_section
from components.student_performance.evaluation import evaluation_section
from components.student_performance.model import train_models
from components.student_performance.prediction import prediction_section
from components.student_performance.tree import tree_section


st.set_page_config(page_title="Student Performance", layout="wide")
st.title("Student Performance")
st.markdown(
    f"Explore Portuguese course outcomes and predict whether a student's final grade "
    f"will fall below {PASS_GRADE}/20."
)

data = load_dataset()
with st.sidebar:
    st.header("Decision tree settings")
    max_depth = st.slider("Maximum depth", 1, 12, 4)
    min_samples_leaf = st.slider("Minimum students per leaf", 1, 40, 10)
    ccp_alpha = st.slider("Cost-complexity pruning (ccp_alpha)", 0.0, 0.10, 0.0, 0.001)

early, grades, training, validation, holdout = train_models(
    data, max_depth, min_samples_leaf, ccp_alpha
)
eda, evaluation, tree, prediction = st.tabs(
    ["Dataset & EDA", "Model comparison", "Decision trees", "Predict risk"]
)
with eda:
    eda_section(data)
with evaluation:
    evaluation_section(early, grades, training, validation, holdout)
with tree:
    tree_section(early, grades, training)
with prediction:
    prediction_section(early, grades, data)
