import streamlit as st
from components.portfolio.profile_picture import profile_picture
from components.portfolio.personal_details import personal_details

def hero_section():
    c1, c2 = st.columns([1, 3], gap="medium", vertical_alignment="center")
    profile_picture(c1)
    personal_details(c2)
    st.divider()
