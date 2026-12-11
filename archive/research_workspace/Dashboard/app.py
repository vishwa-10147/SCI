import streamlit as st
from config import APP_TITLE, APP_SUBTITLE, APP_DESCRIPTION, PAGE_SECTIONS
from components.layout import load_css, render_sidebar, render_page_header
from utils.data_loader import load_datasets, load_figure_paths
from pages import home, dataset_explorer, sqm, sci, awe, adaptive_ekf, standard_ekf, performance, statistics, figures, paper_assets, about


def initialize_state():
    if "page_sections" not in st.session_state:
        st.session_state.page_sections = PAGE_SECTIONS
    if "sidebar_page" not in st.session_state:
        st.session_state.sidebar_page = PAGE_SECTIONS[0]
    if "frame_slider" not in st.session_state:
        st.session_state.frame_slider = 0
    if "frame_slider_sidebar" not in st.session_state:
        st.session_state.frame_slider_sidebar = st.session_state.frame_slider
    if "run_demo" not in st.session_state:
        st.session_state.run_demo = False
    if "export_report" not in st.session_state:
        st.session_state.export_report = False
    if "dataset_choice" not in st.session_state:
        st.session_state.dataset_choice = "gps_imu_processed"
    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode = True


def main():
    st.set_page_config(
        page_title=APP_TITLE,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    load_css()
    initialize_state()
    datasets = load_datasets()
    figure_paths = load_figure_paths()

    # Render the sidebar and allow it to update session state.
    # The sidebar returns the currently selected page from the selectbox.
    selected_page = render_sidebar(
        st.session_state.sidebar_page,
        st.session_state.frame_slider_sidebar,
        799,
    )

    # Sidebar buttons set flags in session state.
    # The main app processes those flags on the next rerun.
    if st.session_state.run_demo:
        st.session_state.sidebar_page = "Dataset Explorer"
        st.session_state.run_demo = False
    if st.session_state.export_report:
        st.success("Export functionality is ready. Add report generation next.")
        st.session_state.export_report = False

    # Use the selected sidebar page to render the corresponding page content.
    selected_page = st.session_state.sidebar_page

    st.markdown(f"# {APP_TITLE}")
    st.markdown(f"### {APP_SUBTITLE}")
    st.markdown(f"{APP_DESCRIPTION}")
    st.divider()

    page_map = {
        "Home": lambda: home.render(datasets, figure_paths),
        "Dataset Explorer": lambda: dataset_explorer.render(datasets),
        "Sensor Quality Metrics (SQM)": lambda: sqm.render(datasets),
        "Sensor Confidence Index (SCI)": lambda: sci.render(datasets),
        "Adaptive Weight Estimation (AWE)": lambda: awe.render(datasets),
        "Adaptive EKF": lambda: adaptive_ekf.render(datasets),
        "Standard EKF": lambda: standard_ekf.render(datasets),
        "Performance Comparison": lambda: performance.render(datasets),
        "Statistical Analysis": lambda: statistics.render(datasets),
        "Publication Figures": lambda: figures.render(figure_paths),
        "Paper Assets": lambda: paper_assets.render(datasets),
        "About": lambda: about.render(),
    }

    page_map.get(selected_page, lambda: home.render(datasets, figure_paths))()


if __name__ == "__main__":
    main()
