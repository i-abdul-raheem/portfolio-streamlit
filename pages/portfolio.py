import pandas as pd
import streamlit as st

st.title("Bike Demand Prediction")
st.divider()
code = st.code
code(
    """
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
""",
    language="python",
)
code("""
df = pd.read_csv("data/hour.csv")
df.head()
""")
df = pd.read_csv("data/hour.csv")
st.dataframe(df.head())
