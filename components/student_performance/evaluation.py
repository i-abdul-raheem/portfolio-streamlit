import pandas as pd
import streamlit as st
from sklearn.metrics import confusion_matrix, f1_score

from components.student_performance.dataset import EARLY_FEATURES, GRADE_FEATURES, PASS_GRADE
from components.student_performance.model import model_inputs


def comparison(early, grades, records):
    target = records["G3"].lt(PASS_GRADE)
    left, right = st.columns(2)
    for panel, title, model, features in (
        (left, "Without G1 and G2", early, EARLY_FEATURES),
        (right, "With G1 and G2", grades, EARLY_FEATURES + GRADE_FEATURES),
    ):
        predictions = model.predict(model_inputs(records, features))
        matrix = confusion_matrix(target, predictions, labels=[False, True])
        with panel:
            st.markdown(f"**{title}**")
            st.metric("At-risk F1", f"{f1_score(target, predictions, zero_division=0):.3f}")
            st.caption(f"Tree depth {model.get_depth()} · {model.get_n_leaves()} leaves")
            st.table(pd.DataFrame(
                matrix,
                index=["Actual meets cutoff", "Actual at risk"],
                columns=["Predicted meets cutoff", "Predicted at risk"],
            ))


def evaluation_section(early, grades, training, validation, holdout):
    st.subheader("Validation results")
    st.write(
        f"Both models use the same stratified split of {len(training)} training, "
        f"{len(validation)} validation, and {len(holdout)} test records. "
        "Use validation F1 to tune the sidebar settings."
    )
    st.caption(
        "The at-risk group is the positive class for F1. Both trees use balanced class "
        "weights so students below the cutoff have more influence during training."
    )
    comparison(early, grades, validation)
    if st.button("Evaluate on the held-out test set"):
        st.subheader("Held-out test results")
        comparison(early, grades, holdout)
