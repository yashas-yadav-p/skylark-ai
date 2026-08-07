import streamlit as st
from components.sidebar import render_sidebar
from components.navbar import render_navbar
from components.tables import render_data_table
from utils.api import get_boards


render_sidebar()
render_navbar("Monday.com Boards")

# Controls
col1, col2 = st.columns([3, 1])
with col1:
    search_query = st.text_input("Search Boards", placeholder="Enter board name...")
with col2:
    st.write("")
    st.write("")
    if st.button("🔄 Refresh", use_container_width=True):
        st.rerun()

st.markdown("---")

with st.spinner("Fetching boards..."):
    data, error = get_boards()

if error:
    st.error(f"Could not connect to backend. Error: {error}")
elif data:
    boards = data.get("boards", [])
    
    # Filter
    if search_query:
        boards = [b for b in boards if search_query.lower() in b.get("name", "").lower()]

    if boards:
        render_data_table(boards)
    else:
        st.info("No boards found matching your search criteria.")
else:
    st.info("No boards found or no data returned by the backend.")
