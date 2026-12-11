import streamlit as st
from components.layout import render_page_header
from components.charts import create_scatter_trajectory, create_line_chart


def render(datasets):
    render_page_header("Adaptive EKF", "Explore the adaptive extended Kalman filter trajectory and state.")
    df = datasets.get("adaptive_ekf", None)
    if df is None or df.empty:
        st.warning("Adaptive EKF state data is unavailable.")
        return

    latest = df.iloc[-1]
    cols = st.columns(4)
    cols[0].metric("Position X", f"{latest['x']:.3f}")
    cols[1].metric("Position Y", f"{latest['y']:.3f}")
    cols[2].metric("Velocity X", f"{latest['vx']:.3f}")
    cols[3].metric("Velocity Y", f"{latest['vy']:.3f}")

    st.plotly_chart(create_scatter_trajectory(df, x="x", y="y", title="Adaptive EKF Vehicle Path"), use_container_width=True)
    st.plotly_chart(create_line_chart(df, x="frame", y=["vx", "vy"], title="Adaptive EKF Velocity Timeline"), use_container_width=True)
