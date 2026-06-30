from fastapi import APIRouter, HTTPException
from services.storage import datasets

router = APIRouter(
    tags=["Dashboard Designer"]
)

@router.post("/dashboard-designer/{dataset_id}")
async def dashboard_designer(
    dataset_id: str,
    payload: dict
):

    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    prompt = payload.get(
        "prompt",
        ""
    ).lower()

    df = datasets[dataset_id]

    dashboard = {
        "title": prompt,
        "widgets": []
    }

    if "sales" in prompt:

        dashboard["widgets"].append({
            "type": "kpi",
            "title": "Total Sales",
            "column": " Sales"
        })

        dashboard["widgets"].append({
            "type": "trend",
            "title": "Sales Trend",
            "column": " Sales"
        })

    if "profit" in prompt:

        dashboard["widgets"].append({
            "type": "kpi",
            "title": "Profit",
            "column": "Profit"
        })

        dashboard["widgets"].append({
            "type": "trend",
            "title": "Profit Trend",
            "column": "Profit"
        })

    if "executive" in prompt:

        dashboard["widgets"].append({
            "type": "scorecard",
            "title": "Executive Scorecard"
        })

        dashboard["widgets"].append({
            "type": "forecast",
            "title": "Forecast"
        })

    if len(dashboard["widgets"]) == 0:

        dashboard["widgets"].append({
            "type": "summary",
            "title": "General Overview"
        })

    return dashboard
