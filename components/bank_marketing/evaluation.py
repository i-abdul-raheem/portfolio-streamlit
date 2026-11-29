import pandas as pd
import streamlit as st
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    recall_score,
    roc_auc_score,
)

from components.bank_marketing.model import THRESHOLD


def evaluation_section(record_count, y_test, probabilities):
    st.subheader("Logistic regression on later records")
    st.write(f"Training records: {record_count - len(y_test):,} · Test records: {len(y_test):,}")
    predicted = probabilities >= THRESHOLD
    average_precision, auc, recall, brier = st.columns(4)
    average_precision.metric("Average precision", f"{average_precision_score(y_test, probabilities):.3f}")
    auc.metric("ROC AUC", f"{roc_auc_score(y_test, probabilities):.3f}")
    recall.metric("Subscription recall", f"{recall_score(y_test, predicted):.1%}")
    brier.metric("Brier score", f"{brier_score_loss(y_test, probabilities):.3f}")
    st.caption(
        f"The test subscription rate is {y_test.mean():.1%}, which is the average "
        "precision baseline for random ranking. Lower Brier scores are better."
    )

    st.subheader(f"Confusion matrix at a {THRESHOLD:.0%} cutoff")
    matrix = confusion_matrix(y_test, predicted, labels=[False, True])
    st.table(
        pd.DataFrame(
            matrix,
            index=["Actual no", "Actual yes"],
            columns=["Predicted no", "Predicted yes"],
        )
    )
