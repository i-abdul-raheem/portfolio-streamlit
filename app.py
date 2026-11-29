import streamlit as st

home = st.Page(
    "pages/portfolio_page.py", title="About Me", icon=":material/person:", default=True
)

bike_demand = st.Page(
    "pages/bike_demand_page.py",
    title="Bike Demand Prediction",
    icon=":material/pedal_bike:",
    url_path="bike-demand",
)

pg = st.navigation([home, bike_demand])

pg.run()
