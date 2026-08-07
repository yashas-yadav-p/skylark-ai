from fastapi import APIRouter
from services.monday_service import fetch_boards, fetch_board_items

router = APIRouter()

@router.get("/boards")
def get_boards():
    return fetch_boards()

@router.get("/boards/{board_id}/items")
def get_board_items(board_id: str):
    return fetch_board_items(board_id)