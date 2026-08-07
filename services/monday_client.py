import requests
from config import API_URL, HEADERS

class MondayClient:

    def __init__(self):
        self.url = API_URL
        self.headers = HEADERS

    def run_query(self, query, variables=None):
        try:
            response = requests.post(
                self.url,
                json={
                    "query": query,
                    "variables": variables or {}
                },
                headers=self.headers,
                timeout=20
            )

            response.raise_for_status()

            result = response.json()

            if "errors" in result:
                raise Exception(result["errors"])

            return result["data"]

        except requests.exceptions.RequestException as e:
            raise Exception(f"Monday API Error: {e}")