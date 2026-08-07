from fastapi import APIRouter
from pydantic import BaseModel
from services.metrics_service import calculate_metrics

router = APIRouter()

class ReportRequest(BaseModel):
    period: str

@router.post("/leadership-update")
def generate_report(request: ReportRequest):
    metrics = calculate_metrics()
    kpis = metrics.get("kpis", {})
    pipeline = kpis.get("pipeline_value", {}).get("value", "$0")
    active_deals = kpis.get("active_deals", {}).get("value", "0")
    active_wo = kpis.get("active_work_orders", {}).get("value", "0")
    wo_completion = kpis.get("completion_rate", {}).get("value", "0%")
    
    summary = f"For the period of **{request.period}**, the business maintains an active pipeline of **{pipeline}** across {active_deals} open deals. Operational execution shows {active_wo} active work orders."
    wins = f"- Maintained {wo_completion} completion rate on Work Orders.\n- Pipeline robust at {pipeline}."
    risks = "- Data synchronization from deals might be delayed depending on Monday.com rate limits."
    recommendations = "1. **Sales:** Focus on accelerating the " + active_deals + " open deals.\n2. **Operations:** Review the " + active_wo + " active work orders to improve the completion rate."
    
    return {
        "summary": summary,
        "wins": wins,
        "risks": risks,
        "recommendations": recommendations
    }
