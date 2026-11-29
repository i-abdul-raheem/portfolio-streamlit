import streamlit as st

projects = [
    {
        "title": "Fraud Shield",
        "link": "https://github.com/i-abdul-raheem/fraud-shield",
        "tech_stack": ["Python", "Scikit-learn", "NumPy", "Pandas", "Matplotlib"],
        "description": "Building a fraud transaction detection model using the PaySim dataset, with scikit-learn for model training and Streamlit for UI.",
    },
    {
        "title": "Memory",
        "link": "https://github.com/i-abdul-raheem/memory",
        "tech_stack": [
            "React",
            "Python",
            "FastAPI",
            "LangChain",
            "OpenAI Whisper",
            "ChromaDB",
        ],
        "description": "Full-stack conversational memory app with document ingestion, semantic retrieval, and audio transcription.",
    },
    {
        "title": "Talent Intelligence",
        "link": "https://github.com/i-abdul-raheem/talent-intelligence",
        "tech_stack": [
            "React",
            "TypeScript",
            "Python",
            "FastAPI",
            "LangChain",
            "Transformers",
            "ChromaDB",
        ],
        "description": "Personal rebuild of a RAG-based candidate search platform with an API backend and a web frontend for candidate retrieval and ranking.",
    },
]


def project_section():
    md = st.markdown
    md("## Personal Projects")
    for project in projects:
        md(
            f"##### [{project.get('title', 'UNKNOWN')}]({project.get('link', '#personal-projects')})"
        )
        md(project.get("description", ""))
        if len((project.get("tech_stack", []))) > 0:
            md(f"**Tech Stack:** {", ".join(project.get("tech_stack", []))}")
