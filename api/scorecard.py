from fastapi import APIRouter, HTTPException
from services.storage import datasets

router = APIRouter()

@router.get("/scorecard/{dataset_id}")
async def scorecard(dataset_id: str):

    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    df = datasets[dataset_id]

    revenue = (
        float(df[" Sales"].sum())
        if " Sales" in df.columns
        else 0
    )

    profit = (
        float(df["Profit"].sum())
        if "Profit" in df.columns
        else 0
    )

    units_sold = (
        float(df["Units Sold"].sum())
        if "Units Sold" in df.columns
        else 0
    )

    profit_margin = (
        round((profit / revenue) * 100, 2)
        if revenue > 0
        else 0
    )

    return {
        "revenue": revenue,
        "profit": profit,
        "profit_margin": profit_margin,
        "units_sold": units_sold,
        "status": (
            "Healthy"
            if profit_margin > 10
            else "Needs Attention"
        )
    }
