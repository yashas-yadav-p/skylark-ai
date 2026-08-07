from services.monday_service import fetch_board_items

def parse_float(val):
    try:
        if val is None or val == "":
            return 0.0
        # Remove commas or quotes if any
        val = str(val).replace(",", "").replace('"', '').strip()
        return float(val)
    except Exception:
        return 0.0

def calculate_metrics():
    # Board IDs based on Monday output
    deals_board_id = "5030487401"
    work_orders_board_id = "5030487426"

    # Fetch Data
    deals_data = fetch_board_items(deals_board_id, limit=50)
    work_orders_data = fetch_board_items(work_orders_board_id, limit=50)

    # Process Deals
    total_pipeline = 0.0
    active_deals = 0
    deal_status_counts = {}
    pipeline_by_sector = {}

    deals_items = []
    if deals_data and "boards" in deals_data and deals_data["boards"]:
        deals_items = deals_data["boards"][0].get("items_page", {}).get("items", [])

    for item in deals_items:
        cols = {col["id"]: col.get("text", "") for col in item.get("column_values", [])}
        # In Deals board, status seems to be in color_mm6022ny, numeric in numeric_mm60653z, sector in color_mm60v9yx
        status = cols.get("color_mm6022ny", "Unknown")
        value_str = cols.get("numeric_mm60653z", "0")
        sector = cols.get("color_mm60v9yx", "Unknown")

        value = parse_float(value_str)

        if status == "Open":
            active_deals += 1
            total_pipeline += value

        # Status count
        deal_status_counts[status] = deal_status_counts.get(status, 0) + 1

        # Sector pipeline
        if status == "Open" and value > 0:
            pipeline_by_sector[sector] = pipeline_by_sector.get(sector, 0.0) + value

    # Process Work Orders
    active_work_orders = 0
    completed_work_orders = 0
    work_order_status_counts = {}

    wo_items = []
    if work_orders_data and "boards" in work_orders_data and work_orders_data["boards"]:
        wo_items = work_orders_data["boards"][0].get("items_page", {}).get("items", [])

    for item in wo_items:
        cols = {col["id"]: col.get("text", "") for col in item.get("column_values", [])}
        # In WO board, status seems to be in color_mm60fr3c
        status = cols.get("color_mm60fr3c", "Unknown")

        work_order_status_counts[status] = work_order_status_counts.get(status, 0) + 1

        if status.lower() not in ["completed", "closed", "fully billed"]:
            active_work_orders += 1
        else:
            completed_work_orders += 1

    # Formulate Charts Data
    deal_status_chart = [{"status": k, "count": v} for k, v in deal_status_counts.items()]
    sector_chart = [{"sector": k, "value": v} for k, v in pipeline_by_sector.items()]
    wo_chart = [{"status": k, "count": v} for k, v in work_order_status_counts.items()]

    win_rate = "N/A"
    completion_rate = "0%"
    total_wo = active_work_orders + completed_work_orders
    if total_wo > 0:
        completion_rate = f"{round((completed_work_orders / total_wo) * 100)}%"

    return {
        "kpis": {
            "pipeline_value": {"value": f"${total_pipeline:,.0f}", "change": "N/A"},
            "active_deals": {"value": str(active_deals), "change": "N/A"},
            "active_work_orders": {"value": str(active_work_orders), "change": "N/A"},
            "win_rate": {"value": win_rate, "change": "N/A"},
            "completion_rate": {"value": completion_rate, "change": "N/A"},
            "revenue": {"value": "Calculated upon close", "change": "N/A"},
            "avg_deal_size": {"value": f"${total_pipeline/active_deals:,.0f}" if active_deals > 0 else "$0", "change": "N/A"}
        },
        "charts": {
            "revenue_trend": [], # Hard to calculate without timeseries close data
            "pipeline_sector": sector_chart,
            "deal_status": deal_status_chart,
            "work_orders": wo_chart
        },
        "recent_activities": [
            {"Item": item["name"], "Board": "Deals"} for item in deals_items[:3]
        ]
    }
