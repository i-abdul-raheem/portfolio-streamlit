import streamlit as st


def sidebar_section():
    with st.sidebar:
        st.header("Dataset & model")
        test_size = st.slider("Test data (%)", 10, 50, 30, 5) / 100
        st.caption(
            "The notebook uses 70% training and 30% testing. Observations are sorted by date and hour before splitting."
        )
    return test_size
