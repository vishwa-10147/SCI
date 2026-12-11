import streamlit as st
from components.layout import render_page_header
from components.charts import create_bar_chart, create_line_chart


def render(datasets):
    render_page_header("Performance Comparison", "Compare raw GPS, standard EKF, and adaptive EKF performance.")
    df = datasets.get("publication_comparison", None)
    if df is None or df.empty:
        st.warning("Performance comparison data is unavailable.")
        return

    st.markdown("### Summary statistics")
    st.dataframe(df, use_container_width=True)
    st.markdown("### Error comparison")
    st.plotly_chart(create_bar_chart(df, x="Method", y=["Position RMSE", "Velocity RMSE", "Heading RMSE"], title="RMSE Comparison"), use_container_width=True)
    st.plotly_chart(create_bar_chart(df, x="Method", y=["Position MAE", "Velocity MAE", "Heading MAE"], title="MAE Comparison"), use_container_width=True)
