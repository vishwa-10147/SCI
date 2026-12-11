import streamlit as st
from components.layout import render_page_header


def render(datasets):
    render_page_header("Paper Assets", "Access algorithm steps, equations, captions, and tables.")
    steps = datasets.get("algorithm_steps", None)
    equations = datasets.get("equation_list", None)
    captions = datasets.get("figure_captions", None)

    if steps is not None and not steps.empty:
        st.markdown("### Algorithm steps")
        st.dataframe(steps, use_container_width=True)
    if equations is not None and not equations.empty:
        st.markdown("### Equation list")
        st.dataframe(equations, use_container_width=True)
    if captions is not None and not captions.empty:
        st.markdown("### Figure captions")
        st.dataframe(captions, use_container_width=True)
