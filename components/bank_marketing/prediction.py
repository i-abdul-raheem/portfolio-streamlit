from calendar import monthrange

import pandas as pd
import streamlit as st

from components.bank_marketing.dataset import FEATURES, MONTHS


def category_input(data, column, label):
    options = sorted(data[column].unique())
    return st.selectbox(label, options, index=options.index(data[column].mode().iat[0]))


def numeric_input(values, label):
    return st.number_input(
        label,
        min_value=int(values.min()),
        max_value=int(values.max()),
        value=int(values.median()),
    )


def prediction_section(model, data):
    st.subheader("Predict a term deposit subscription")
    has_history = st.checkbox("Client was contacted in a previous campaign")

    with st.form("bank_subscription_prediction"):
        client, contact_plan = st.columns(2)
        with client:
            st.markdown("**Client profile**")
            age = numeric_input(data["age"], "Age (years)")
            balance = numeric_input(data["balance"], "Average annual balance (€)")
            job = category_input(data, "job", "Job")
            marital = category_input(data, "marital", "Marital status")
            education = category_input(data, "education", "Education")
            credit_default = st.checkbox("Credit in default")
            housing = st.checkbox("Housing loan")
            loan = st.checkbox("Personal loan")
        with contact_plan:
            st.markdown("**Contact plan**")
            contact = category_input(data, "contact", "Planned contact channel")
            day = numeric_input(data["day"], "Planned day of the month")
            month = st.selectbox("Planned month", MONTHS, format_func=str.title)
            campaign = numeric_input(data["campaign"], "Campaign contacts including this call")
            if has_history:
                pdays = numeric_input(data.loc[data["pdays"].ge(0), "pdays"], "Days since previous contact")
                previous = numeric_input(data.loc[data["previous"].gt(0), "previous"], "Contacts in previous campaigns")
                poutcome = category_input(data, "poutcome", "Previous campaign outcome")
            else:
                pdays, previous, poutcome = -1, 0, "unknown"
        submitted = st.form_submit_button("Predict subscription")

    if submitted:
        if day > monthrange(2000, MONTHS.index(month) + 1)[1]:
            st.error("Choose a day that exists in the planned month.")
            return
        observation = pd.DataFrame(
            [{
                "age": age,
                "balance": balance,
                "day": day,
                "campaign": campaign,
                "pdays": pdays,
                "previous": previous,
                "job": job,
                "marital": marital,
                "education": education,
                "default": "yes" if credit_default else "no",
                "housing": "yes" if housing else "no",
                "loan": "yes" if loan else "no",
                "contact": contact,
                "month": month,
                "poutcome": poutcome,
            }],
            columns=FEATURES,
        )
        probability = model.predict_proba(observation)[0, 1]
        st.metric("Estimated subscription probability", f"{probability:.1%}")
