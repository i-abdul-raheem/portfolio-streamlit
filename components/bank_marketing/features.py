import streamlit as st

from components.bank_marketing.dataset import CATEGORICAL, NUMERIC


def features_section():
    st.subheader("Features available before the call")
    st.write(
        "Call duration is excluded because it becomes available after the call. "
        "The subscription outcome is the target."
    )
    st.table(
        {
            "Features": [", ".join(NUMERIC), ", ".join(CATEGORICAL)],
            "Preprocessing": ["Standard scaling", "One-hot encoding"],
        }
    )
    st.caption(
        "The pipeline learns preprocessing from training rows and applies it to "
        "the later holdout records and new predictions."
    )
