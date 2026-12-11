import streamlit as st
from components.layout import render_page_header
from components.charts import create_line_chart, create_pie_chart, create_bar_chart


def render(datasets):
    render_page_header("Adaptive Weight Estimation (AWE)", "Compare dynamic sensor weights for adaptive fusion.")
    df = datasets.get("adaptive_sensor_weights", None)
    if df is None or df.empty:
        st.warning("Adaptive weight data is unavailable.")
        return

    latest = df.iloc[-1]
    cols = st.columns(3)
    cols[0].metric("GPS Weight", f"{latest['gps_weight']:.2f}")
    cols[1].metric("IMU Weight", f"{latest['imu_weight']:.2f}")
    cols[2].metric("Camera Weight", f"{latest['camera_weight']:.2f}")

    st.plotly_chart(create_line_chart(df, x="frame", y=["gps_weight", "imu_weight", "camera_weight"], title="Adaptive Weights Over Time"), use_container_width=True)
    st.plotly_chart(create_pie_chart([latest['gps_weight'], latest['imu_weight'], latest['camera_weight']], ["GPS", "IMU", "Camera"], "Latest Adaptive Weight Distribution"), use_container_width=True)
    st.plotly_chart(create_bar_chart(df.tail(30), x="frame", y=["gps_weight", "imu_weight", "camera_weight"], title="Recent Weights"), use_container_width=True)
