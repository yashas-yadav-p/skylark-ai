import streamlit as st

def chat_message(role, content, confidence=None, warnings=None):
    """Renders a single chat message."""
    if role == "user":
        with st.chat_message("user"):
            st.markdown(content)
    else:
        with st.chat_message("assistant"):
            st.markdown(content)
            
            if confidence is not None:
                st.caption(f"Confidence Score: {confidence}%")
                
            if warnings:
                for warning in warnings:
                    st.warning(warning, icon="⚠️")
