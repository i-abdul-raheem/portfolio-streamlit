import streamlit as st

skills = {
    "Frontend": ["React.js", "Streamlit"],
    "Backend": ["Python", "TypeScript", "Node.js", "FastAPI", "Express.js", "Pydantic"],
    "AI/ML": [
        "Tensorflow",
        "PyTorch",
        "Scikit-Learn",
        "Langchain",
        "LlamaIndex",
        "Vector Databases",
        "spaCy",
        "Prompt Engineering",
    ],
    "Data Analysis": ["Numpy", "Pandas", "Matplotlib"],
    "Databases": ["SQL", "PostgreSQL", "MongoDB"],
    "DevOps": ["Docker", "Git", "Kubernetes", "Terraform", "CI/CD", "Linux"],
    "Cloud Platforms": [
        "Google Cloud Platform (GCP)",
        "Amazon Web Services (AWS)",
        "Azure",
    ],
}


def skills_section():
    md = st.markdown
    md("## Technical Skills")
    for key, values in skills.items():
        md(f"**{key}:** {', '.join(values)}")
    st.divider()
