import streamlit as st
from components.sidebar import render_sidebar
from components.navbar import render_navbar
from components.footer import render_footer
from components.metric_cards import metric_card
from components.charts import render_line_chart, render_pie_chart, render_bar_chart
from components.tables import render_data_table
from utils.api import get_metrics

# Initialize

render_sidebar()
render_navbar("Executive Dashboard")

# Fetch Data
with st.spinner("Loading metrics..."):
    data, error = get_metrics()

if error:
    st.error(f"Could not load dashboard data from backend. Error: {error}")
elif not data:
    st.info("No dashboard metrics returned by the backend yet. (Note: The /metrics backend endpoint may not be implemented yet).")
    st.stop()

# KPI Cards
kpis = data.get("kpis", {})
col1, col2, col3, col4 = st.columns(4)
with col1:
    metric_card("Revenue", kpis.get("revenue", {}).get("value", "N/A"), kpis.get("revenue", {}).get("change", "0%"), "💰")
    metric_card("Completion Rate", kpis.get("completion_rate", {}).get("value", "N/A"), kpis.get("completion_rate", {}).get("change", "0%"), "✅")
with col2:
    metric_card("Pipeline Value", kpis.get("pipeline_value", {}).get("value", "N/A"), kpis.get("pipeline_value", {}).get("change", "0%"), "📊")
    metric_card("Avg Deal Size", kpis.get("avg_deal_size", {}).get("value", "N/A"), kpis.get("avg_deal_size", {}).get("change", "0%"), "📈")
with col3:
    metric_card("Active Deals", kpis.get("active_deals", {}).get("value", "N/A"), kpis.get("active_deals", {}).get("change", "0%"), "🤝")
with col4:
    metric_card("Win Rate", kpis.get("win_rate", {}).get("value", "N/A"), kpis.get("win_rate", {}).get("change", "0%"), "🏆")
    metric_card("Active Work Orders", kpis.get("active_work_orders", {}).get("value", "N/A"), kpis.get("active_work_orders", {}).get("change", "0%"), "📋")

st.markdown("---")

# Charts
charts = data.get("charts", {})
c1, c2 = st.columns(2)
with c1:
    render_line_chart(charts.get("revenue_trend"), "month", "revenue", "Revenue Trend (YTD)")
    render_pie_chart(charts.get("deal_status"), "status", "count", "Deal Status")
with c2:
    render_pie_chart(charts.get("pipeline_sector"), "sector", "value", "Pipeline by Sector")
    render_bar_chart(charts.get("work_orders"), "status", "count", "Work Order Status")

st.markdown("---")

# Recent Activities Table
st.subheader("Recent Activities")
render_data_table(data.get("recent_activities"))

render_footer()
