import numpy as np
import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


START_DATE = pd.Timestamp("2011-01-01")


@st.cache_data
def prepare(df):
    df = df.copy()
    df["dteday"] = pd.to_datetime(df["dteday"])
    df = df.sort_values(["dteday", "hr"], kind="stable").reset_index(drop=True)
    X = df.drop(columns=["instant", "yr", "casual", "registered", "cnt"])
    y = df["cnt"]
    X = X.assign(days_since_start=(X["dteday"] - START_DATE).dt.days)
    X = X.drop(columns="dteday")
    return df, X, encode_features(X), y


def encode_features(X):
    X_encoded = pd.get_dummies(X, columns=["season", "weathersit"], dtype=int)
    for feature, period in {"mnth": 12, "hr": 24, "weekday": 7}.items():
        angle = 2 * np.pi * X_encoded[feature] / period
        X_encoded[f"{feature}_sin"] = np.sin(angle)
        X_encoded[f"{feature}_cos"] = np.cos(angle)
        X_encoded = X_encoded.drop(columns=feature)
    return X_encoded


@st.cache_data
def train(X, y, test_size):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, shuffle=False
    )
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    model = LinearRegression().fit(X_train_scaled, y_train)
    predictions = model.predict(X_test_scaled)
    return (
        y_train,
        y_test,
        predictions,
        pd.Series(model.coef_, index=X.columns, name="Coefficient"),
        scaler,
        model,
    )
