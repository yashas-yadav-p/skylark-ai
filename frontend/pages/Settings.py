import streamlit as st
from components.sidebar import render_sidebar
from components.navbar import render_navbar
from utils.api import health_check
from utils.session import init_session_state


init_session_state()
render_sidebar()
render_navbar("System Settings")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Connection Settings")
    backend_url = st.text_input("Backend URL", value=st.session_state.backend_url)
    
    if st.button("Test Connection"):
        with st.spinner("Testing connection..."):
            # Update temp
            st.session_state.backend_url = backend_url
            if health_check():
                st.success("Successfully connected to backend!")
            else:
                st.error("Failed to connect to backend. Please check the URL and ensure the server is running.")

with col2:
    st.subheader("Preferences")
    theme = st.selectbox("Theme", ["Dark", "Light"], index=0 if st.session_state.theme == "Dark" else 1)
    auto_refresh = st.toggle("Auto-Refresh Dashboards", value=st.session_state.auto_refresh)
    refresh_interval = st.number_input("Refresh Interval (seconds)", min_value=10, max_value=3600, value=st.session_state.refresh_interval)
    model_name = st.selectbox("AI Model", ["gpt-4-turbo", "gpt-3.5-turbo", "claude-3-opus", "llama-3"], index=0)

st.markdown("---")
if st.button("Save Settings", type="primary"):
    st.session_state.backend_url = backend_url
    st.session_state.theme = theme
    st.session_state.auto_refresh = auto_refresh
    st.session_state.refresh_interval = refresh_interval
    st.session_state.model_name = model_name
    st.success("Settings saved successfully!")
    st.rerun()
