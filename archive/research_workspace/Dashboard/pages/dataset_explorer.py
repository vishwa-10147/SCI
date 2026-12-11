import streamlit as st
import pandas as pd
from pathlib import Path
from components.layout import render_page_header

DATASET_IMAGE_DIR = Path(__file__).resolve().parent.parent.parent / "Datasets" / "KITTI" / "2011_09_26" / "2011_09_26_drive_0001_sync" / "image_00" / "data"


def get_camera_image_path(frame_index: int) -> Path:
    filename = f"{frame_index:010d}.png"
    return DATASET_IMAGE_DIR / filename


def render(datasets, frame_index=None):
    render_page_header("Dataset Explorer", "Inspect GPS, IMU, and camera data frames.")
    selected_dataset = st.session_state.get("sidebar_dataset_choice", "gps_imu_processed")
    dataset_name = st.selectbox(
        "Select dataset for exploration",
        ["gps_imu_processed", "gps_imu_raw"],
        index=["gps_imu_processed", "gps_imu_raw"].index(selected_dataset),
        key="dataset_choice",
    )
    df = datasets.get(dataset_name, pd.DataFrame())
    if df.empty:
        st.warning("Dataset not available in ProcessedData.")
        return

    if "dataset_frame_slider" not in st.session_state:
        st.session_state.dataset_frame_slider = frame_index if frame_index is not None else 0
    frame_index = st.slider(
        "Frame index",
        0,
        max(0, len(df) - 1),
        st.session_state.dataset_frame_slider,
        key="dataset_frame_slider",
        step=1,
    )
    row = df.iloc[frame_index]

    col1, col2 = st.columns([1.3, 1])
    with col1:
        st.markdown("### Frame data")
        st.dataframe(pd.DataFrame(row).rename(columns={0: "Value"}), height=380)
    with col2:
        st.markdown("### Camera preview")
        image_path = get_camera_image_path(frame_index)
        if image_path.exists():
            st.image(str(image_path), caption=f"Frame {frame_index}", width=420)
        else:
            st.warning("Camera preview asset not found.")

    def go_previous():
        st.session_state.dataset_frame_slider = max(0, frame_index - 1)

    def go_next():
        st.session_state.dataset_frame_slider = min(len(df) - 1, frame_index + 1)

    nav_col1, nav_col2, nav_col3 = st.columns(3)
    nav_col1.button("Previous", on_click=go_previous)
    nav_col2.button("Play", on_click=go_next, key="play_button")
    nav_col3.button("Next", on_click=go_next)

    st.markdown("### GPS + IMU metrics")
    metrics = {
        "Latitude": row.get("lat", "N/A"),
        "Longitude": row.get("lon", "N/A"),
        "Altitude": row.get("alt", "N/A"),
        "Roll": row.get("roll", "N/A"),
        "Pitch": row.get("pitch", "N/A"),
        "Yaw": row.get("yaw", "N/A"),
    }
    st.write(metrics)
