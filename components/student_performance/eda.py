import pandas as pd
import streamlit as st

from components.student_performance.dataset import (
    FEATURE_LABELS, PASS_GRADE, STUDY_HOURS, TRAVEL_TIME,
)


def eda_section(data):
    target = data["G3"].lt(PASS_GRADE)
    count, grade, risk = st.columns(3)
    count.metric("Student records", f"{len(data):,}")
    grade.metric("Mean final grade", f"{data['G3'].mean():.1f}/20")
    risk.metric(f"Scored below {PASS_GRADE}/20", f"{target.mean():.1%}")

    st.subheader("Final grades by student characteristic")
    labels = {**FEATURE_LABELS, "age": "Age", "school": "School"}
    characteristic = st.selectbox("Group students by", list(labels), format_func=labels.get)
    groups = data[characteristic]
    if characteristic == "absences":
        groups = pd.cut(groups, [-1, 0, 4, 9, float("inf")], labels=["0", "1–4", "5–9", "10+"])
    summary = (
        data.assign(Group=groups, At_risk=target)
        .groupby("Group", observed=True)
        .agg(Students=("G3", "size"), Mean_grade=("G3", "mean"), Risk_rate=("At_risk", "mean"))
        .reset_index()
    )
    if characteristic in ("studytime", "traveltime"):
        codes = STUDY_HOURS if characteristic == "studytime" else TRAVEL_TIME
        summary["Group"] = summary["Group"].map(codes)
    summary["Group"] = summary["Group"].astype(str)
    summary["Below cutoff (%)"] = (100 * summary.pop("Risk_rate")).round(1)
    st.bar_chart(summary, x="Group", y="Below cutoff (%)", sort=False)
    st.dataframe(summary.round(2), hide_index=True)
    st.caption("Group differences are descriptive. Check the student counts when comparing rates.")
    with st.expander("Dataset preview"):
        st.dataframe(data.head(100), hide_index=True)
    st.markdown("[UCI Student Performance dataset](https://doi.org/10.24432/c5tg7t)")
