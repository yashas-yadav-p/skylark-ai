import streamlit as st

def render_navbar(title):
    """Renders a simple top navbar / header."""
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title(title)
    with col2:
        # Placeholder for top-right actions (like notifications or user profile)
        st.write("")
    st.markdown("---")
