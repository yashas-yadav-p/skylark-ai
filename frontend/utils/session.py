import streamlit as st
from utils.constants import DEFAULT_BACKEND_URL

def init_session_state():
    """Initializes Streamlit session state variables."""
    if "backend_url" not in st.session_state:
        st.session_state.backend_url = DEFAULT_BACKEND_URL
    
    if "theme" not in st.session_state:
        st.session_state.theme = "Dark"
        
    if "auto_refresh" not in st.session_state:
        st.session_state.auto_refresh = False
        
    if "refresh_interval" not in st.session_state:
        st.session_state.refresh_interval = 60
        
    if "model_name" not in st.session_state:
        st.session_state.model_name = "gpt-4-turbo"
        
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
