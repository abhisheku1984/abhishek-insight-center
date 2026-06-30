from fastapi import APIRouter

router = APIRouter()

@router.get("/chart-recommendation/{dataset_id}")
async def chart_recommendation(dataset_id: str):
    return {
        "recommendations": [
            {
                "column": "Profit",
                "chart": "Bar Chart",
                "reason": "Compare values"
            }
        ]
    }

