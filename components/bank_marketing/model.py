import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from components.bank_marketing.dataset import CATEGORICAL, FEATURES, NUMERIC, TARGET


THRESHOLD = 0.5


@st.cache_resource
def train(data, test_fraction):
    X_train, X_test, y_train, y_test = train_test_split(
        data[FEATURES], data[TARGET].eq("yes"), test_size=test_fraction, shuffle=False
    )
    if y_train.nunique() < 2 or y_test.nunique() < 2:
        raise ValueError("Choose a test size that includes both outcomes in each period.")

    preprocessing = ColumnTransformer(
        [
            ("numeric", StandardScaler(), NUMERIC),
            ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
        ]
    )
    model = make_pipeline(preprocessing, LogisticRegression(max_iter=1000))
    model.fit(X_train, y_train)
    return model, y_test, model.predict_proba(X_test)[:, 1]
