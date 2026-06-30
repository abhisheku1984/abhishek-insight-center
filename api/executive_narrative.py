from fastapi import APIRouter, HTTPException
from services.storage import datasets

router = APIRouter(
    tags=["Executive Narrative"]
)

@router.get("/executive-narrative/{dataset_id}")
async def executive_narrative(dataset_id: str):

    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    df = datasets[dataset_id]

    revenue = 0
    profit = 0

    if " Sales" in df.columns:
        revenue = float(df[" Sales"].sum())

    if "Profit" in df.columns:
        profit = float(df["Profit"].sum())

    margin = 0

    if revenue > 0:
        margin = round(
            (profit / revenue) * 100,
            2
        )

    narrative = f"""
Revenue generated was {revenue:,.0f}.
Total profit achieved was {profit:,.0f}.

Current profit margin stands at {margin}%.

Business performance indicates
{'strong profitability' if margin > 15 else 'moderate profitability'}.

Focus should be on improving
high performing segments while
controlling operational costs.
"""

    return {
        "narrative": narrative
    }
