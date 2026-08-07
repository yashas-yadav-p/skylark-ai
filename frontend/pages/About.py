import streamlit as st
from components.sidebar import render_sidebar
from components.navbar import render_navbar


render_sidebar()
render_navbar("About Nexus BI Agent")

st.markdown("### Overview")
st.write("""
Nexus BI Agent is a modern, production-quality SaaS analytics dashboard designed to connect with a FastAPI backend and Monday.com. 
It leverages AI to provide executive insights, answer complex data queries, and monitor data quality.
""")

st.markdown("### Architecture")
st.info("""
**Frontend:** Streamlit, Plotly, Pandas, Requests
**Backend:** FastAPI, Python
**Integrations:** Monday.com API, OpenAI (for Chat)
""")

st.markdown("### System Information")
st.write("**Version:** 1.0.0")
st.write("**Developed by:** Nexus Corp Engineering")
st.write("**Support:** support@nexuscorp.demo")

st.markdown("---")
st.markdown("[View Source on GitHub ↗](#)")
