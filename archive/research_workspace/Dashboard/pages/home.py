import streamlit as st
from components.layout import render_page_header


def render(datasets, figure_paths):
    render_page_header("Home", "Modern research dashboard for adaptive sensor fusion.")
    cols = st.columns([2, 1])
    with cols[0]:
        st.markdown("### Project Overview")
        st.info(
            "This dashboard visualizes the research outputs from the Adaptive Sensor Fusion Framework for Autonomous Vehicles, highlighting sensor quality, confidence, adaptive weights, and EKF performance."
        )
        st.markdown("#### Quick insights")
        st.markdown(
            "- Demonstration-ready visualizations for journal and conference audiences.\n"
            "- Uses existing processed data, figures, and statistics without recomputing research outputs.\n"
            "- Professional dark UI with responsive analytics layout."
        )
    with cols[1]:
        if figure_paths:
            sample = list(figure_paths.values())[0]
            st.image(sample, caption="Adaptive fusion trajectory overview", width=520)
        else:
            st.markdown("### Project visuals will appear here when figures are available.")
    st.divider()
    stats = st.columns(3)
    stats[0].metric("Processed frames", len(datasets.get("gps_imu_processed", [])))
    stats[1].metric("Research figures", len(figure_paths))
    stats[2].metric("Data sources", 4)
