import streamlit as st
from components.layout import render_page_header


def render(datasets):
    render_page_header("Statistical Analysis", "Publication-ready tables and hypothesis summaries.")
    ttest = datasets.get("paired_ttest", None)
    ci = datasets.get("confidence_interval", None)
    improvement = datasets.get("improvement_summary", None)
    summary = datasets.get("publication_summary", None)

    if ttest is None or ttest.empty:
        st.warning("Paired t-test data is unavailable.")
    else:
        st.markdown("### Paired t-test")
        st.dataframe(ttest, use_container_width=True)

    if ci is None or ci.empty:
        st.warning("Confidence interval data is unavailable.")
    else:
        st.markdown("### Confidence intervals")
        st.dataframe(ci, use_container_width=True)

    if improvement is not None and not improvement.empty:
        st.markdown("### Improvement percentages")
        st.dataframe(improvement, use_container_width=True)

    if summary is not None and not summary.empty:
        st.markdown("### Publication summary")
        st.dataframe(summary, use_container_width=True)
