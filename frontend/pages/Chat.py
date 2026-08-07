import streamlit as st
from components.sidebar import render_sidebar
from components.navbar import render_navbar
from components.chat_box import chat_message
from utils.api import chat
from utils.session import init_session_state

# Initialize

init_session_state()
render_sidebar()
render_navbar("AI Analyst Chat")

# Suggested questions
st.markdown("### Suggested Questions")
sug_cols = st.columns(4)
suggestions = [
    "How is our pipeline performing?",
    "Show revenue this quarter.",
    "What are the biggest risks?",
    "Summarize operations."
]

selected_suggestion = None
for i, col in enumerate(sug_cols):
    with col:
        if st.button(suggestions[i], use_container_width=True):
            selected_suggestion = suggestions[i]

st.markdown("---")

# Chat Interface
chat_container = st.container()
with chat_container:
    for msg in st.session_state.chat_history:
        chat_message(
            role=msg["role"], 
            content=msg["content"], 
            confidence=msg.get("confidence"),
            warnings=msg.get("warnings")
        )

# Input
user_input = st.chat_input("Ask about your data...")

# Handle Input
if selected_suggestion:
    user_input = selected_suggestion

if user_input:
    # Append user message
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with chat_container:
        chat_message("user", user_input)
    
    # Fetch AI response
    with st.spinner("Analyzing..."):
        response_data, error = chat(user_input, st.session_state.chat_history[:-1])
        
        if error:
            ai_content = f"Sorry, I encountered an error: {error}"
            confidence = None
            warnings = ["Backend connection failed."]
        elif response_data:
            ai_content = response_data.get("answer", "I couldn't process that.")
            confidence = response_data.get("confidence", 95)
            warnings = response_data.get("warnings", [])
        else:
            # No mock response
            ai_content = "The chat endpoint returned an empty response. The backend logic may not be fully implemented yet."
            confidence = None
            warnings = ["Empty response received from backend."]
            
        # Append AI message
        st.session_state.chat_history.append({
            "role": "assistant", 
            "content": ai_content,
            "confidence": confidence,
            "warnings": warnings
        })
        
        # Rerun to display
        st.rerun()
