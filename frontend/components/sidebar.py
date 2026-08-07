import streamlit as st
from utils.api import health_check
from utils.constants import APP_TITLE

def render_sidebar():
    """Renders the common sidebar for all pages."""
    with st.sidebar:
        st.markdown(f"## 🏢 {APP_TITLE}")
        st.markdown("---")
        

        
        # Backend Connection Status
        st.markdown("### System Status")
        is_connected = health_check()
        if is_connected:
            st.success("🟢 Backend Connected")
        else:
            st.error("🔴 Backend Disconnected")
            
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
            
        st.markdown("---")
        st.markdown("👤 **User**: Executive (Demo)")
