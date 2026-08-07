import streamlit as st
from components.sidebar import render_sidebar
from components.navbar import render_navbar
from utils.api import leadership_update


render_sidebar()
render_navbar("Leadership Report")

col1, col2 = st.columns([1, 3])
with col1:
    st.markdown("### Configuration")
    time_period = st.selectbox("Time Period", ["This Week", "This Month", "This Quarter", "Year to Date"])
    
    if st.button("Generate Report", type="primary", use_container_width=True):
        st.session_state.generate_report = True
        
    st.markdown("---")
    st.markdown("### Export")
    st.button("📄 Export to PDF (Coming Soon)", disabled=True, use_container_width=True)
    st.download_button("📝 Export Markdown", data="# Leadership Report...", file_name="report.md", use_container_width=True)

with col2:
    if st.session_state.get("generate_report", False):
        with st.spinner("Generating AI Leadership Report..."):
            data, error = leadership_update(time_period)
            
            if error:
                st.error(f"Could not connect to backend to generate report. Error: {error}")
            elif data:
                st.markdown(f"## Executive Summary: {time_period}")
                st.write(data.get("summary", "No summary provided by the backend."))
                
                st.markdown("### 🏆 Key Wins")
                st.write(data.get("wins", "No wins provided."))
                
                st.markdown("### ⚠️ Primary Risks")
                st.write(data.get("risks", "No risks provided."))
                
                st.markdown("### 💡 Recommendations")
                st.write(data.get("recommendations", "No recommendations provided."))
            else:
                st.info("The backend returned an empty report. The `/leadership-update` endpoint may not be implemented yet.")
    else:
        st.info("Select a time period and click 'Generate Report' to view insights.")
