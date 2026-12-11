import streamlit as st
from pathlib import Path
from config import COLORS


def load_css():
    style_path = Path(__file__).resolve().parent.parent / "styles" / "style.css"
    if style_path.exists():
        with open(style_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def render_sidebar(selected_page, frame_index, frame_max):
    logo_path = Path(__file__).resolve().parent.parent / "assets" / "logo.svg"
    if logo_path.exists():
        st.sidebar.image(str(logo_path), width=200)
    st.sidebar.markdown("## Navigation")

    # Initialize the sidebar page if not already set.
    # This ensures the app has a selected page on first load.
    if "sidebar_page" not in st.session_state:
        st.session_state.sidebar_page = selected_page

    # The selectbox updates `st.session_state.sidebar_page` automatically.
    # The returned `page` is also the current page selection for the app.
    page = st.sidebar.selectbox(
        "Choose a dashboard page",
        st.session_state.page_sections,
        index=st.session_state.page_sections.index(st.session_state.sidebar_page),
        key="sidebar_page",
    )
    st.sidebar.divider()
    st.sidebar.markdown("## Dataset selector")

    # Dataset selection is stored in session state for use by pages.
    st.sidebar.selectbox("Select dataset", ["gps_imu_processed", "gps_imu_raw"], key="sidebar_dataset_choice")

    # Frame index slider is shared across the app and stored in session state.
    st.sidebar.slider("Frame index", 0, frame_max, frame_index, step=1, key="frame_slider")

    # Run demo sets a session state flag that the main app uses to switch pages.
    if st.sidebar.button("Run demo"):
        st.session_state.run_demo = True

    # Export report sets a separate flag, handled in the main app.
    if st.sidebar.button("Export report"):
        st.session_state.export_report = True
    st.sidebar.divider()
    st.sidebar.markdown("## Display options")

    # Dark mode is preserved in session state during navigation.
    st.sidebar.checkbox("Dark mode", value=True, key="dark_mode")
    return page


def render_page_header(title, subtitle=None, actions=None):
    st.markdown(f"<div class='section-title'>{title}</div>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<div class='section-subtitle'>{subtitle}</div>", unsafe_allow_html=True)
    if actions:
        cols = st.columns(len(actions))
        for col, (label, callback) in zip(cols, actions):
            if col.button(label):
                callback()


def render_kpi(title, value, delta=None, unit="", icon=""):
    card = f"<div class='kpi-card'><div class='kpi-title'>{title}</div><div class='kpi-value'>{value}{unit}</div>"
    if delta is not None:
        card += f"<div class='kpi-meta'>{delta}</div>"
    card += "</div>"
    st.markdown(card, unsafe_allow_html=True)
