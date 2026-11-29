import pandas as pd
import streamlit as st

languages = pd.DataFrame(
    {
        "Listening": ["C1", "B1"],
        "Reading": ["C1", "B1"],
        "Speaking": ["C1", "A2"],
        "Writing": ["C1", "B1"],
    },
    ["English", "German"],
)


def language_section():
    st.markdown("## Language Skills")
    st.dataframe(languages)
    st.divider()
