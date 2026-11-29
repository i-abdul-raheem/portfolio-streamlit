import streamlit as st

seminars = [
    {
        "title": "Counterfactual Visual Explaination",
        "location": "University of Marburg",
        "description": "Presented a lecture at the University of Marburg on Counterfactual Visual Explanation, showing how predictions of concept-based methods change when objects, attributes, or semantic concepts change.",
        "others": "**Reference Paper:** https://arxiv.org/abs/2607.22544",
    }
]


def seminar_section():
    md = st.markdown
    md("## Seminars")
    for seminar in seminars:
        md(f"#### {seminar.get("title", "UNKNOWN")} | {seminar.get("location", "UNKNOWN")}")
        md(f"{seminar.get("description", "")}")
        md(f"{seminar.get("others", "")}")
