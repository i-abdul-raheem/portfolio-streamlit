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

bank_marketing = st.Page(
    "pages/bank_marketing_page.py",
    title="Bank Marketing Prediction",
    icon=":material/account_balance:",
    url_path="bank-marketing",
)

student_performance = st.Page(
    "pages/student_performance_page.py",
    title="Student Performance",
    icon=":material/school:",
    url_path="student-performance",
)

pg = st.navigation([home, bike_demand, bank_marketing, student_performance])

pg.run()
