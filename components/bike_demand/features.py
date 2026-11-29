import pandas as pd
import streamlit as st


def features_section(X, X_encoded):
    st.subheader("Feature selection")
    st.markdown("""
- `instant`: Record identifier with no independent semantic meaning.
- `yr`: Replaced by `days_since_start`.
- `casual` and `registered`: Their sum equals `cnt`, so they would leak the target.
- `cnt`: Target vector rather than an input feature.
""")
    st.subheader("Encoding strategy")
    st.table(
        pd.DataFrame(
            {
                "Features": [
                    "season, weathersit",
                    "hr, mnth, weekday",
                    "holiday, workingday",
                    "dteday",
                ],
                "Treatment": [
                    "One-hot encoding",
                    "Cyclical encoding",
                    "Keep binary",
                    "Days since 2011-01-01",
                ],
            }
        )
    )
    st.latex(r"x_{sin}=\sin\left(\frac{2\pi x}{T}\right)")
    st.latex(r"x_{cos}=\cos\left(\frac{2\pi x}{T}\right)")
    st.caption("Periods: hour = 24, month = 12, weekday = 7.")
    st.markdown("**Before categorical and cyclical encoding**")
    st.dataframe(X.head(10), use_container_width=True)
    st.markdown("**Encoded feature matrix**")
    st.dataframe(X_encoded.head(10), use_container_width=True)
    st.download_button(
        "Download encoded features",
        X_encoded.to_csv(index=False),
        "encoded_features.csv",
        "text/csv",
    )
    st.caption(
        "Faithful to the notebook: pandas get_dummies is applied before splitting. For production, fit an encoder on training data instead."
    )
