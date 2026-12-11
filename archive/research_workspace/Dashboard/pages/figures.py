import streamlit as st
from components.layout import render_page_header
from pathlib import Path


def render(figure_paths):
    render_page_header("Publication Figures", "Review generated figures with zoom and download support.")
    if not figure_paths:
        st.warning("No figure assets were found in the repository.")
        return

    for label, path in figure_paths.items():
        if Path(path).exists():
            st.image(path, caption=label.replace("_", " ").title(), width=720)
            st.download_button(f"Download {label}", Path(path).read_bytes(), file_name=Path(path).name)
        else:
            st.warning(f"Figure asset not found: {path}")
