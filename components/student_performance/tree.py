import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from sklearn.tree import plot_tree

from components.student_performance.dataset import (
    BINARY_FEATURES, EARLY_FEATURES, FEATURE_LABELS, GRADE_FEATURES, PASS_GRADE,
    STUDY_HOURS, TRAVEL_TIME,
)
from components.student_performance.model import model_inputs


def describe_split(feature, threshold, left):
    label = FEATURE_LABELS[feature]
    if feature in BINARY_FEATURES:
        return f"{label}: {'no' if left else 'yes'}"
    if feature in ("studytime", "traveltime"):
        codes = STUDY_HOURS if feature == "studytime" else TRAVEL_TIME
        matches = [name for code, name in codes.items() if (code <= threshold) == left]
        return f"{label}: {' or '.join(matches)}"
    return f"{label} {'≤' if left else '>'} {threshold:g}"


def early_warning_rules(model, training):
    assignments = model.apply(model_inputs(training, EARLY_FEATURES))
    counts = pd.DataFrame({
        "leaf": assignments,
        "at_risk": training["G3"].lt(PASS_GRADE).to_numpy(),
    }).groupby("leaf")["at_risk"].agg(["size", "sum"])
    tree = model.tree_
    rules = []
    pending = [(0, [])]
    while pending:
        node, conditions = pending.pop()
        left, right = tree.children_left[node], tree.children_right[node]
        if left == right:
            if model.classes_[tree.value[node, 0].argmax()]:
                students, at_risk = counts.loc[node]
                rules.append({
                    "Rule": " and ".join(conditions) or "All students",
                    "Training students": students,
                    "Below cutoff": at_risk,
                    "Below cutoff (%)": round(100 * at_risk / students, 1),
                })
            continue
        feature = EARLY_FEATURES[tree.feature[node]]
        threshold = tree.threshold[node]
        pending.append((right, conditions + [describe_split(feature, threshold, False)]))
        pending.append((left, conditions + [describe_split(feature, threshold, True)]))
    return sorted(rules, key=lambda rule: rule["Below cutoff"], reverse=True)


def tree_section(early, grades, training):
    variant = st.radio("Tree to visualize", ["Without G1 and G2", "With G1 and G2"], horizontal=True)
    model, features = (
        (early, EARLY_FEATURES) if variant == "Without G1 and G2"
        else (grades, EARLY_FEATURES + GRADE_FEATURES)
    )
    st.caption(
        "The plot shows up to three levels of splits. Support flags use 0 for no and 1 for yes. "
        "Study time and travel time use ordered category codes from 1 to 4."
    )
    figure, axes = plt.subplots(figsize=(16, 7), layout="constrained")
    try:
        plot_tree(
            model, max_depth=2, feature_names=features,
            class_names=["Meets cutoff", "At risk"], filled=True, rounded=True,
            impurity=False, fontsize=9, ax=axes,
        )
        st.pyplot(figure)
    finally:
        plt.close(figure)

    st.subheader("Most important early-warning rules")
    rules = early_warning_rules(early, training)
    if rules:
        st.caption(
            "Each row is a complete path to an at-risk prediction, ranked by how many "
            "below-cutoff training students it covers."
        )
        st.dataframe(pd.DataFrame(rules[:5]), hide_index=True)
    else:
        st.info("The current early-warning tree has no leaves that predict at risk.")
