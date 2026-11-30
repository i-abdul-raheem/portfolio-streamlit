import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from components.student_performance.dataset import BINARY_FEATURES, EARLY_FEATURES, GRADE_FEATURES, PASS_GRADE


def model_inputs(data, features):
    inputs = data[features].copy()
    for column in BINARY_FEATURES:
        inputs[column] = inputs[column].eq("yes").astype(int)
    return inputs


@st.cache_resource
def train_models(data, max_depth, min_samples_leaf, ccp_alpha):
    target = data["G3"].lt(PASS_GRADE)
    training, remaining = train_test_split(
        data, test_size=0.30, stratify=target, random_state=42
    )
    validation, holdout = train_test_split(
        remaining, test_size=0.50, stratify=remaining["G3"].lt(PASS_GRADE), random_state=42
    )

    models = []
    for features in (EARLY_FEATURES, EARLY_FEATURES + GRADE_FEATURES):
        model = DecisionTreeClassifier(
            max_depth=max_depth,
            min_samples_leaf=min_samples_leaf,
            ccp_alpha=ccp_alpha,
            class_weight="balanced",
            random_state=42,
        )
        model.fit(model_inputs(training, features), training["G3"].lt(PASS_GRADE))
        models.append(model)

    return *models, training, validation, holdout
