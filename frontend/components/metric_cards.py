import streamlit as st

def metric_card(title, value, change, icon):
    """
    Renders a modern metric card.
    
    Args:
        title (str): The title of the metric.
        value (str): The main value to display.
        change (str): The percentage change or trend (e.g., '+5%', '-2%').
        icon (str): Emoji icon for the card.
    """
    # Determine color based on change
    if change.startswith("+"):
        change_color = "#10B981"  # Success green
    elif change.startswith("-"):
        change_color = "#EF4444"  # Danger red
    else:
        change_color = "#888888"  # Neutral gray

    html_content = f"""
    <div style="
        background-color: #1e1e2d;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border: 1px solid #2d2d3f;
        margin-bottom: 16px;
    ">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <span style="color: #a0a0b0; font-size: 14px; font-weight: 500;">{title}</span>
            <span style="font-size: 20px;">{icon}</span>
        </div>
        <div style="font-size: 28px; font-weight: 700; color: #ffffff; margin-bottom: 8px;">
            {value}
        </div>
        <div style="color: {change_color}; font-size: 13px; font-weight: 600;">
            {change} <span style="color: #a0a0b0; font-weight: 400;">vs last month</span>
        </div>
    </div>
    """
    st.markdown(html_content, unsafe_allow_html=True)
