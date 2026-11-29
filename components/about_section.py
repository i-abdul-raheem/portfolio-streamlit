import streamlit as st

points = [
    "Full-Stack AI Developer with <u>3+ years</u> of experience building production AI apps.",
    "End-to-end RAG pipelines: ingestion, chunking, embeddings, vector search, LLM orchestration.",
    "Deployed and scaled on AWS and Azure with Docker, Terraform, and CI/CD.",
    "Collaborated with clients in <u>Germany</u>, <u>the USA</u>, and the <u>Netherlands</u> across web, desktop, metaverse, e-learning, and energy.",
]


def about_section():
    md = st.markdown
    md("## About me")
    for point in points:
        md(f"- {point}", unsafe_allow_html=True)
    st.divider()
