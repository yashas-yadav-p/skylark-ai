import requests
import streamlit as st
from utils.constants import DEFAULT_BACKEND_URL

def get_base_url():
    """Retrieve the base URL from session state or use default."""
    if "backend_url" in st.session_state:
        return st.session_state.backend_url
    return DEFAULT_BACKEND_URL

def handle_request(method, endpoint, **kwargs):
    """Generic request handler with error handling."""
    url = f"{get_base_url()}{endpoint}"
    try:
        response = requests.request(method, url, timeout=10, **kwargs)
        response.raise_for_status()
        return response.json(), None
    except requests.exceptions.RequestException as e:
        return None, str(e)

def health_check():
    """Check if the backend is reachable."""
    try:
        response = requests.get(f"{get_base_url()}/health", timeout=3)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def get_metrics():
    """Fetch dashboard metrics."""
    # In a real scenario, this hits the backend.
    # For now, we mock if backend is down, or hit the real endpoint if available.
    data, error = handle_request("GET", "/metrics")
    return data, error

def get_boards():
    """Fetch monday.com boards."""
    data, error = handle_request("GET", "/boards")
    return data, error

def chat(message, history=None):
    """Send a chat message to the AI agent."""
    payload = {"message": message, "history": history or []}
    data, error = handle_request("POST", "/chat", json=payload)
    return data, error

def leadership_update(time_period):
    """Generate a leadership report."""
    payload = {"period": time_period}
    data, error = handle_request("POST", "/leadership-update", json=payload)
    return data, error
