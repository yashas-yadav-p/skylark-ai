import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def render_line_chart(data, x_col, y_col, title):
    """Renders a line chart."""
    if not data:
        st.info("No data available for chart.")
        return
        
    df = pd.DataFrame(data)
    fig = px.line(df, x=x_col, y=y_col, title=title, template="plotly_dark")
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
    st.plotly_chart(fig, use_container_width=True)

def render_pie_chart(data, names_col, values_col, title):
    """Renders a pie chart."""
    if not data:
        st.info("No data available for chart.")
        return
        
    df = pd.DataFrame(data)
    fig = px.pie(df, names=names_col, values=values_col, title=title, template="plotly_dark", hole=0.4)
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
    st.plotly_chart(fig, use_container_width=True)

def render_bar_chart(data, x_col, y_col, title):
    """Renders a bar chart."""
    if not data:
        st.info("No data available for chart.")
        return
        
    df = pd.DataFrame(data)
    fig = px.bar(df, x=x_col, y=y_col, title=title, template="plotly_dark")
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
    st.plotly_chart(fig, use_container_width=True)
