import streamlit as st

educations = [
    {
        "degree": "M.Sc. Data Science",
        "institute": "University of Marburg",
        "link": "https://uni-marburg.de",
        "start_date": "15/04/2024",
        "end_date": "31/10/2027",
        "location": "Marburg, Germany",
        "other": "**Specialization:** Natural Language Processing, Large Language Models",
    },
    {
        "degree": "BS Compute Science",
        "institute": "University of Management and Technology",
        "link": "https://www.umt.edu.pk/",
        "start_date": "01/01/2023",
        "end_date": "15/02/2024",
        "location": "Lahore Pakistan",
    },
]


def education_section():

    md = st.markdown
    md("## Education")
    for education in educations:
        md(
            f"### {education.get('degree', 'unknown')} | {education.get('location', 'unknown')}"
        )
        md(
            f"###### [{education.get('institute', 'Unknown')}]({education.get('link', 'https://google.com')}) | {education.get('start_date', 'unknown')} - {education.get('end_date', 'unknown')}"
        )
        md(f"{education.get('other', '')}")
    st.divider()
