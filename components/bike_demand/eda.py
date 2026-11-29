import pandas as pd
import streamlit as st


def eda_section(df, nulls):
    st.subheader("Dataset overview")
    st.dataframe(df.head(100), use_container_width=True)
    left, right = st.columns(2)
    with left:
        st.markdown("**Data types and null counts**")
        st.dataframe(
            pd.DataFrame({"Data type": df.dtypes.astype(str), "Null count": nulls}),
            use_container_width=True,
        )
    with right:
        st.markdown("**Integer-coded feature values**")
        integer_features = df.drop(
            columns=["instant", "yr", "casual", "registered", "cnt"]
        ).select_dtypes(include="integer")
        st.dataframe(
            pd.DataFrame(
                {
                    "Feature": integer_features.columns,
                    "Unique values": [
                        ", ".join(map(str, sorted(integer_features[c].unique())))
                        for c in integer_features
                    ],
                }
            ),
            use_container_width=True,
            hide_index=True,
        )
    st.subheader("Demand patterns")
    st.caption("Additional dashboard views of the source data.")
    a, b = st.columns(2)
    with a:
        st.markdown("**Average demand by hour**")
        st.line_chart(df.groupby("hr")["cnt"].mean())
    with b:
        st.markdown("**Average demand by month**")
        st.bar_chart(df.groupby("mnth")["cnt"].mean())
    st.markdown("**Daily total rentals (observed hours)**")
    st.line_chart(df.groupby("dteday")["cnt"].sum())
