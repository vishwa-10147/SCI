import streamlit as st
from components.layout import render_page_header
from components.charts import create_line_chart


def render(datasets):
    render_page_header("Sensor Quality Metrics (SQM)", "Compare GPS, IMU, and Camera quality over time.")
    df = datasets.get("sensor_quality", None)
    if df is None or df.empty:
        st.warning("Sensor quality data is unavailable.")
        return

    st.markdown("### Quality summary")
    cols = st.columns(3)
    cols[0].metric("GPS Quality", f"{df['gps_quality'].mean():.2f}")
    cols[1].metric("IMU Quality", f"{df['imu_quality'].mean():.2f}")
    cols[2].metric("Camera Quality", f"{df['camera_quality'].mean():.2f}")

    fig = create_line_chart(df.reset_index(), x=df.reset_index().index, y=["gps_quality", "imu_quality", "camera_quality"], title="Sensor Quality Metrics per Frame")
    st.plotly_chart(fig, use_container_width=True)
