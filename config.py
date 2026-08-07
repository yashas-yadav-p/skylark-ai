import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read the API key
MONDAY_API_KEY = os.getenv("MONDAY_API_KEY")

# Monday GraphQL API endpoint
API_URL = "https://api.monday.com/v2"

# Common headers for all API requests
HEADERS = {
    "Authorization": MONDAY_API_KEY,
    "Content-Type": "application/json"
}