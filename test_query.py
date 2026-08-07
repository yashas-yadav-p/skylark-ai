import os
import requests
from dotenv import load_dotenv

load_dotenv()
url = "https://api.monday.com/v2"
headers = {"Authorization": os.getenv("MONDAY_API_KEY"), "Content-Type": "application/json"}
query = """
query {
    boards(ids: [5030487426, 5030487401]) {
        id
        name
        items_page(limit: 10) {
            cursor
            items {
                id
                name
                column_values {
                    id
                    value
                    text
                }
            }
        }
    }
}
"""
response = requests.post(url, json={"query": query}, headers=headers)
print(response.json())
