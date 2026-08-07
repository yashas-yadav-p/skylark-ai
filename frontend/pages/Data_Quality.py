import streamlit as st
from components.sidebar import render_sidebar
from components.navbar import render_navbar


render_sidebar()
render_navbar("Data Quality & Integrity")

# Overall Score
st.markdown("### Overall Data Confidence Score")
st.progress(85)
st.caption("85% - Good (Last updated: Today, 08:00 AM)")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Completeness")
    st.write("Missing Values")
    st.progress(92)
    st.caption("92% complete across all core datasets.")
    
    st.write("Data Freshness")
    st.progress(98)
    st.caption("98% of syncs completed successfully in the last 24h.")
    
with col2:
    st.markdown("#### Consistency")
    st.write("Duplicate Records")
    st.progress(88)
    st.caption("Estimated 12% potential duplicates in Leads table.")
    
    st.write("Format Validity")
    st.progress(95)
    st.caption("Invalid dates or currency issues found in 5% of records.")

st.markdown("---")
st.markdown("### Actionable Warnings")
st.warning("**High Priority:** 42 records in 'Opportunities' are missing 'Expected Close Date'.", icon="🚨")
st.warning("**Medium Priority:** Found 18 potential duplicate entries for 'Acme Corp'.", icon="⚠️")
st.info("**Notice:** Monday.com sync for board 'Marketing Q3' was delayed by 5 minutes.", icon="ℹ️")
