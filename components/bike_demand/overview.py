import streamlit as st


def overview_section(df, nulls, duplicates):
    cols = st.columns(4)
    cols[0].metric("Observations", f"{len(df):,}")
    cols[1].metric("Mean hourly rentals", f"{df['cnt'].mean():,.1f}")
    cols[2].metric("Missing values", int(nulls.sum()))
    cols[3].metric("Duplicate timestamps", duplicates)
    st.caption(f"Data period: {df.dteday.min():%d %b %Y} – {df.dteday.max():%d %b %Y}")
