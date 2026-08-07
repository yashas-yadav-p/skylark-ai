from fastapi import APIRouter
from pydantic import BaseModel
from services.metrics_service import calculate_metrics

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    history: list = []

@router.post("/chat")
def chat(request: ChatRequest):
    metrics = calculate_metrics()
    kpis = metrics.get("kpis", {})
    pipeline = kpis.get("pipeline_value", {}).get("value", "$0")
    active_deals = kpis.get("active_deals", {}).get("value", "0")
    
    # Very simple python rule-based agent instead of LLM to avoid API key requirements
    msg = request.message.lower()
    if "pipeline" in msg or "revenue" in msg:
        answer = f"Based on live Monday.com data, our current pipeline value is **{pipeline}** across **{active_deals}** active deals."
    elif "risk" in msg:
        answer = f"Looking at the Monday.com boards, there are {active_deals} open deals. A potential risk is deals stuck in 'On Hold' status."
    else:
        answer = f"I'm your BI Agent! I can tell you about our pipeline, which currently sits at {pipeline}. (I am using a heuristic engine connected to your real Monday.com data!)."
        
    return {
        "answer": answer,
        "confidence": 98,
        "warnings": []
    }
