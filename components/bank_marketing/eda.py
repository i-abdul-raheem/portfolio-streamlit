import streamlit as st

from components.bank_marketing.dataset import MONTHS, TARGET


def eda_section(data):
    subscribers = data[TARGET].eq("yes")
    records, positive, rate = st.columns(3)
    records.metric("Campaign records", f"{len(data):,}")
    positive.metric("Subscriptions", f"{subscribers.sum():,}")
    rate.metric("Subscription rate", f"{subscribers.mean():.1%}")

    st.subheader("Campaign activity by month")
    monthly = data.assign(Subscribed=subscribers).groupby("month")["Subscribed"]
    summary = monthly.agg(Contacts="size", Subscriptions="sum").reindex(MONTHS)
    st.bar_chart(summary.dropna().reset_index(), x="month", y=["Contacts", "Subscriptions"], sort=False)
    st.subheader("Dataset preview")
    st.dataframe(data.head(100), hide_index=True)
    st.markdown("[UCI Bank Marketing dataset](https://archive.ics.uci.edu/dataset/222/bank+marketing)")
