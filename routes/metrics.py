from fastapi import APIRouter
from services.metrics_service import calculate_metrics

router = APIRouter()

@router.get("/metrics")
def get_metrics():
    return calculate_metrics()
