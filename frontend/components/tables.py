import streamlit as st
import pandas as pd

def render_data_table(data, columns=None):
    """Renders an interactive dataframe table."""
    if not data:
        st.info("No data available.")
        return
        
    df = pd.DataFrame(data)
    
    if columns:
        df = df[columns]
        
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
