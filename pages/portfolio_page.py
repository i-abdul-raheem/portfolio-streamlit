import streamlit as st
from dotenv import load_dotenv
from components.portfolio.hero_section import hero_section
from components.portfolio.about_section import about_section
from components.portfolio.experience_section import experience_section
from components.portfolio.education_section import education_section
from components.portfolio.skills_section import skills_section
from components.portfolio.language_section import language_section
from components.portfolio.project_section import project_section
from components.portfolio.seminar_section import seminar_section

st.set_page_config(page_title="Abdul Raheem | AI/ML Engineer", layout="centered")
load_dotenv()
hero_section()
about_section()
experience_section()
education_section()
skills_section()
language_section()
project_section()
seminar_section()
