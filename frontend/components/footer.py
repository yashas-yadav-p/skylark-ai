import streamlit as st

def render_footer():
    """Renders the common footer."""
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #888;'>
            <small>© 2024 Nexus Corp. All rights reserved.</small>
        </div>
        """,
        unsafe_allow_html=True
    )
