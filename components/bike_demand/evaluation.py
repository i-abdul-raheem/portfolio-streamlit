import numpy as np
import pandas as pd
import streamlit as st
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def evaluation_section(df, training):
    st.subheader("Chronological Linear Regression")
    if training is None:
        st.error("Duplicate timestamps detected. Resolve them before model evaluation.")
    else:
        y_train, y_test, pred, coefficients, _, _ = training
        st.write(f"Training: {len(y_train):,} rows | Testing: {len(y_test):,} rows")
        st.caption(
            f"Test period: {df.loc[y_test.index, 'dteday'].min():%d %b %Y} – {df.loc[y_test.index, 'dteday'].max():%d %b %Y}. StandardScaler is fitted only on training data."
        )
        mse = mean_squared_error(y_test, pred)
        a, b, c, d = st.columns(4)
        a.metric("R²", f"{r2_score(y_test, pred):.4f}")
        b.metric("MAE", f"{mean_absolute_error(y_test, pred):.2f}")
        c.metric("RMSE", f"{np.sqrt(mse):.2f}")
        d.metric("MSE", f"{mse:,.2f}")
        st.caption(
            "MAE, RMSE and MSE are additional evaluation views; the source notebook reports R² only."
        )
        comparison = pd.DataFrame(
            {"Actual": y_test.to_numpy(), "Predicted": pred},
            index=pd.DatetimeIndex(
                df.loc[y_test.index, "dteday"]
                + pd.to_timedelta(df.loc[y_test.index, "hr"], unit="h"),
                name="Timestamp",
            ),
        )
        st.markdown("**Actual vs. predicted demand**")
        window = st.selectbox(
            "Displayed test observations",
            [168, 336, 720, len(comparison)],
            format_func=lambda n: (
                f"First {n:,} observations"
                if n != len(comparison)
                else "All observations"
            ),
        )
        st.line_chart(comparison.iloc[:window])
        st.markdown("**Regression coefficients (standardized features)**")
        st.bar_chart(coefficients.sort_values())
        st.caption(
            "Coefficients are not causal effects. Correlated features can make individual coefficients unstable."
        )
        st.download_button(
            "Download predictions",
            comparison.to_csv(),
            "bike_demand_predictions.csv",
            "text/csv",
        )
