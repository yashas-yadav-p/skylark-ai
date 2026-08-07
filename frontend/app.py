import streamlit as st
from utils.session import init_session_state

st.set_page_config(
    page_title="Monday BI Agent",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state first
init_session_state()

# Modern Streamlit Navigation (st.navigation)
pages = {
    "Analytics": [
        st.Page("pages/Dashboard.py", title="Dashboard", icon="🏠", default=True),
        st.Page("pages/Leadership_Report.py", title="Leadership Report", icon="📈"),
        st.Page("pages/Data_Quality.py", title="Data Quality", icon="🧹"),
    ],
    "Integrations & AI": [
        st.Page("pages/Chat.py", title="AI Chat", icon="💬"),
        st.Page("pages/Boards.py", title="Boards", icon="📋"),
    ],
    "System": [
        st.Page("pages/Settings.py", title="Settings", icon="⚙"),
        st.Page("pages/About.py", title="About", icon="ℹ"),
    ]
}

pg = st.navigation(pages)
pg.run()