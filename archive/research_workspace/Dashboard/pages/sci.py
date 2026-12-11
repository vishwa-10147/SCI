import streamlit as st
from components.layout import render_page_header
from components.charts import create_gauge, create_line_chart


def render(datasets):
    render_page_header("Sensor Confidence Index (SCI)", "Evaluate confidence from GPS, IMU, and Camera sensor streams.")
    df = datasets.get("sensor_confidence", None)
    if df is None or df.empty:
        st.warning("Sensor confidence data is unavailable.")
        return

    latest = df.iloc[-1]
    cols = st.columns(3)
    cols[0].plotly_chart(create_gauge(latest["gps_confidence"], "GPS Confidence"), use_container_width=True)
    cols[1].plotly_chart(create_gauge(latest["imu_confidence"], "IMU Confidence"), use_container_width=True)
    cols[2].plotly_chart(create_gauge(latest["camera_confidence"], "Camera Confidence"), use_container_width=True)

    st.plotly_chart(create_line_chart(df, x="frame", y=["gps_confidence", "imu_confidence", "camera_confidence"], title="Sensor Confidence Timeline"), use_container_width=True)
