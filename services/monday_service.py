from services.monday_client import MondayClient

client = MondayClient()


def fetch_boards():
    query = """
    query {
        boards {
            id
            name
        }
    }
    """
    return client.run_query(query)


def fetch_board_items(board_id: str, limit: int = 50):
    query = """
    query($boardId: [ID!], $limit: Int) {
        boards(ids: $boardId) {
            id
            name
            items_page(limit: $limit) {
                items {
                    id
                    name
                    column_values {
                        id
                        text
                    }
                }
            }
        }
    }
    """
    variables = {
        "boardId": [board_id],
        "limit": limit
    }
    return client.run_query(query, variables)
