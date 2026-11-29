import streamlit as st

experiences = [
    {
        "position": "AI/ML Engineer",
        "organisation": "Devster Labs LLC",
        "start_date": "01/02/2024",
        "end_date": "30/06/2026",
        "location": "Austin, TX, USA",
        "other": "(Remote, Part-Time)",
        "points": [
            "Worked as an outsourced AI/ML Engineer at [Diametos GmbH](https://diametos.com/) on their product, [Snorefox](https://snorefox.com/en/).",
            "Led the annotation team of 4 annotators at Devster Labs for [Snorefox](https://snorefox.com/en/) audio data annotation.",
            "Built a multi-tenant asset dashboard for [Loxodon](https://loxodon.eu/) with RBAC, auth, OpenStreetMap, custom map layers, and PostGIS.",
            "Built an AI-based candidate ranking platform for [Devster Labs'](https://devsterlabs.com/) hiring with a RAG chatbot.",
            "Automated candidate retrieval and ranking, cutting manual screening by <u>70%.</u>",
            "Collaborated with international stakeholders in <u>Germany</u> and the <u>Netherlands</u> while working on internal products.",
        ],
    },
    {
        "position": "Software Engineer",
        "organisation": "ConsoleDot",
        "start_date": "01/01/2023",
        "end_date": "15/02/2024",
        "location": "Lahore Pakistan",
        "other": "(On-site, Full-Time)",
        "points": [
            "Outsourced to [Greenbox Mobile Energy GmbH](https://www.greenbox.global/de) to build an online OS for truck drivers and battery stations.",
            "Collaborated as a Full-Stack Developer on [RTSN.xyz](https://rtsn.xyz/) Metaverse platform for creators, handling prompt engineering for AI chat and AI-powered collaboration creation.",
            "Built an attendance system with <u>location verification</u> for reliable check-ins.",
        ],
    },
]


def experience_section():

    md = st.markdown
    md("## Work Experience")
    for experience in experiences:
        md(
            f"### {experience.get('position', 'unknown')} @ {experience.get('organisation', 'Unknown')}"
        )
        md(
            f"###### {experience.get('start_date', 'unknown')} - {experience.get('end_date', 'unknown')} | {experience.get('location', 'unknown')} {experience.get('other', '')}"
        )
        for point in experience.get("points", []):
            md(f"- {point}", unsafe_allow_html=True)
    st.divider()
