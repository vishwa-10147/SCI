import streamlit as st
from components.layout import render_page_header


def render():
    render_page_header("About", "Author, overview, pipeline, and references.")
    st.markdown("### Author")
    st.write("Adaptive Sensor Fusion Research Dashboard — built for demonstration and review.")
    st.markdown("### Research overview")
    st.write(
        "This dashboard presents processed results from an adaptive sensor fusion framework that combines GPS, IMU, and Camera data using quality metrics, confidence indices, adaptive weights, and extended Kalman filtering."
    )
    st.markdown("### References")
    st.write("Data sourced from ProcessedData, Figures, Statistics, and PaperAssets directories.")
